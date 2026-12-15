"""Shared notebook and review-app agent, adapted from WMS 12118."""
import json
import os
from uuid import uuid4

from .client import CASE, Gateway, QUESTION, round_trip
from .database import Evidence, embedding_model

FOLLOW_UP = "Which inspections does the design we selected require?"


def memory_client(connections, provision=False):
    from oracleagentmemory.core import MemoryExtractionConfig, OracleAgentMemory, SchemaPolicy
    from oracleagentmemory.core.embedders import OracleDBEmbedder
    return OracleAgentMemory(
        connection=connections, memory_store_id=os.environ["AIEL_MEMORY_STORE"],
        embedder=OracleDBEmbedder(connection=connections, model=embedding_model(),
                                  embedding_dimension=int(os.environ["AIEL_DB_EMBED_DIM"])),
        schema_policy=SchemaPolicy.CREATE_IF_NECESSARY if provision else SchemaPolicy.REQUIRE_EXISTING,
        memory_extraction_config=MemoryExtractionConfig(extract_memories=False),
    )


class Agent:
    def __init__(self, connections, learner, gateway=None, handoff=None, memory=None):
        self.evidence = Evidence(connections, learner)
        self.learner = learner
        self.gateway = gateway
        self.handoff = handoff
        self.memory = memory

    def recommend(self, retrieve=None):
        passages = (retrieve or self.evidence.retrieve)(QUESTION)
        if "ENG-RPT-01" not in {row["source_id"] for row in passages}:
            raise RuntimeError("The engineering report was not retrieved")
        context = ("Use these report passages and the simulation tool as evidence. "
                   "In the final answer put the selected design letter on the first line as 'Design: <letter>'. "
                   "Explain eligibility and added mass. Cite the source IDs. " + json.dumps(passages))
        result = round_trip(self.gateway, self.handoff, self.evidence.simulations, context)
        return {**result, "passages": passages}

    def save_selection(self, result, selected):
        heading = result["answer"].strip().splitlines()[0].replace("*", "").strip().upper()
        if heading != f"DESIGN: {selected}":
            raise ValueError("Confirm a recommendation that matches the selected design")
        eligible = [row for row in result["simulation_rows"] if row["peak_pct"] <= 100]
        if not eligible or min(eligible, key=lambda row: row["added_kg"])["design"] != selected:
            raise ValueError("Selection does not match the sourcing evidence")
        sources = [row["source_id"] for row in result["passages"]]
        sources += [row["source_id"] for row in result["simulation_rows"]]
        review_id = uuid4().hex
        self.memory.add_memory(
            f"Design {selected} was selected for sourcing in case {CASE}.", user_id=self.learner,
            memory_id=review_id, metadata={"review_id": review_id, "design": selected}, memory_type="fact",
        )
        self.evidence.save(review_id, selected, sources)
        return review_id

    def follow_up(self, review_id, recall, fixed_model):
        records = self.memory.list_memories(
            user_id=self.learner, metadata_filter={"review_id": review_id}, limit=1,
        ) if recall else []
        design = records[0].metadata["design"] if records else None
        plan = self.evidence.plan(design) if design else None
        context = (
            "Answer from the supplied context. If the selected design is unknown, ask which design was selected. "
            "Requirements may come only from a found current test plan. Cite its ID if found. "
            "Say whether the plan is absent or unavailable if the lookup did not return a plan."
        )
        reply, trace = self.gateway.complete(
            self.handoff["tool_route"], [
                {"role": "system", "content": context + " " + json.dumps({"selected_design": design, "current_plan": plan})},
                {"role": "user", "content": FOLLOW_UP},
            ], revision=self.handoff["policy_revision"], expected_model=fixed_model,
        )
        return {"chat_id": uuid4().hex, "answer": reply["content"], "recalled_design": design,
                "plan": plan, "trace": trace}

    def reopen_review(self, review_id):
        review = self.evidence.review(review_id)
        plan = self.evidence.plan(review["design"])
        return {**review, **{name: plan[name] for name in ("plan_status", "plan_id", "required_checks")}}
