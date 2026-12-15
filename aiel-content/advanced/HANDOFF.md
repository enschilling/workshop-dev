# Advanced build handoff

The staged implementation starts at the [Advanced track index](README.md). See the [validation checkpoint](SESSION_CHECKPOINT.md) for local results and live rehearsal inputs.

**Start the Advanced chat here.** Adapt [WMS 12107 for LiteLLM routing](01-model-routing/WORKSHOP_OUTLINE.md) and continue the [combined WMS 12118 Python build](02-rag-memory/WORKSHOP_OUTLINE.md). Eli and Devyn own these builds in the December proposal. The first integration milestone is one design question crossing both workshops in one reservation.

| Boundary | Writer | Reader and check |
| --- | --- | --- |
| A1 → A2 | Save `advanced.policy_file` and `tool_route`; the kit names the gateway environment variable `AIEL_GATEWAY_URL`. | Restart the client, load that policy and route, issue the design question, execute a real simulation tool call and return its result to the model. Compare the serving model and policy revision to the gateway trace. |
| A2 → Tech Trek | Save learner-scoped `review_id` and `review_url`. | Reopen the review app. Its authenticated review endpoint returns the saved design, decision sources and current test-plan status. Retain a scoped recovery review. |

**Environment.** One prewarmed CPU workspace per learner with a persistent project, reference app, pinned LiteLLM runtime, on-demand OCI models, Python/Jupyter, Oracle AI Database 26ai, Agent Memory SDK and review app. Use OCI for model inference and Oracle AI Database for all Advanced document vector retrieval and durable agent memory. A Python client can speak an OpenAI-compatible API to the gateway. OpenAI-assisted editing belongs to the later Tech Trek. Include each model’s input, image and tool-call capabilities in the reservation preflight.

**Source trail.** Start with the WMS 12107 reference app in `oci/oci-model-optimize-enterprise-ai` and the sibling `workshop-dev/oci-genai-advanced-model-routing/runtime` for gateway traces, usage capture and fallback examples. For WMS 12118, resume the *Zero to Hero (Agents and Agent Memory)* chat and its `automated-workshop-validation/outputs/zero-to-hero/combined-workshop/Workshop-Blueprint.txt`. The November 30 ZIP contains both original notebooks in `reference/notebooks/`. The current preview uses scripted responses. Reuse its interaction design and replace the backing path with the actual routed agent, database and scoped memory.

**First paired rehearsal.** Export the route as learner A. Open a fresh A2 process as A and complete a tool call with that saved configuration. Save B, reopen a fresh conversation, retrieve TP-B-01 and open the same decision in the review app. Repeat from the recovery checkpoint and verify learner B cannot retrieve A’s saved review. Time each session separately. Tech Trek starts with the working app.

**Prompt for the new chat**

> Use the workshop-development and workshop-validation skills. Work in workshop-dev/aiel-content/advanced. Read HANDOFF.md and both outlines. Adapt 12107 so LiteLLM makes and records the routing decision. Continue the 12118 consolidation as a single runnable Python flow, using the saved route, Oracle AI Database retrieval and scoped memory. Start with a real tool-call round trip across the handoff. Verify the saved review through the app and pilot each 75-minute path. Defer Tech Trek authoring.
