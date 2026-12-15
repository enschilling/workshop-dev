"""Live rehearsal and evidence capture for the notebook and review path."""
import argparse
import base64
import json
import os
from pathlib import Path
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from .agent import Agent, memory_client
from .client import Gateway, load_checkpoint
from .database import pool
from .lab1 import mark, write_json


def review_url(review_id):
    return os.environ["AIEL_REVIEW_URL"].rstrip("/") + "/review?id=" + review_id


def review_read(learner, password, path):
    base = os.environ["AIEL_REVIEW_URL"].rstrip("/")
    auth = base64.b64encode(f"{learner}:{password}".encode()).decode()
    with urlopen(Request(base + path, headers={"Authorization": "Basic " + auth}), timeout=20) as response:
        return response.read()


def verify_review(learner, review_id):
    path = "/api/reviews/" + review_id
    secret = os.environ["AIEL_REVIEW_PASSWORD"]
    if b"Asterion Design Review" not in review_read(learner, secret, "/review?id=" + review_id):
        raise RuntimeError("Review page failed to open")
    review = json.loads(review_read(learner, secret, path))
    if review["learner_id"] != learner or review["design"] != "B" or review["plan_id"] != "TP-B-01":
        raise RuntimeError("Unexpected saved-review response")
    other = os.environ["AIEL_OTHER_LEARNER_ID"]
    if other == learner:
        raise ValueError("Isolation check requires a different learner")
    other_secret = os.environ["AIEL_OTHER_REVIEW_PASSWORD"]
    review_read(other, other_secret, "/review")
    try:
        review_read(other, other_secret, path)
    except HTTPError as error:
        if error.code != 404:
            raise
        return review
    raise RuntimeError("Another authenticated learner can read the review")


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--state", type=Path, default=Path("state"))
    parser.add_argument("--recovery", action="store_true")
    args = parser.parse_args()
    state = args.state
    log = state / "timing.jsonl"
    mark(log, "a2-automated-start")
    learner = os.environ["AIEL_LEARNER_ID"]
    route = load_checkpoint(state / "handoff.json")
    with pool() as connections:
        memory = memory_client(connections)
        try:
            agent = Agent(connections, learner, Gateway(), route, memory)
            result = agent.recommend()
            review_id = agent.save_selection(result, "B")
            write_json(state / ("recovery-review.json" if args.recovery else "review.json"),
                       {"review_id": review_id, "review_url": review_url(review_id)})
            fixed = result["traces"][0]["serving_model"]
            off = agent.follow_up(review_id, False, fixed)
            on = agent.follow_up(review_id, True, fixed)
            if off["recalled_design"] is not None or on["recalled_design"] != "B":
                raise RuntimeError("Memory comparison failed")
            if on["plan"]["plan_id"] != "TP-B-01" or sorted(on["plan"]["required_checks"]) != ["Leak test", "Mounting inspection"]:
                raise RuntimeError("Unexpected plan evidence")
            if agent.evidence.plan("A")["plan_status"] != "absent":
                raise RuntimeError("Expected absent plan for design A")
            cross_memory = memory.list_memories(
                user_id=os.environ["AIEL_OTHER_LEARNER_ID"], metadata_filter={"review_id": review_id}, limit=1,
            )
            if cross_memory:
                raise RuntimeError("Another learner can recall this review")
            review = verify_review(learner, review_id)
            write_json(state / "a2-pilot-evidence.json",
                       {"recommendation": result, "off": off, "on": on, "review": review, "other_learner_http": 404})
        finally:
            memory.close()
    mark(log, "a2-automated-finish")


if __name__ == "__main__":
    main()
