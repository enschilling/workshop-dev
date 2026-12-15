# AI Builders Advanced

Both 75-minute workshops run in the same prewarmed attendee reservation. Keep the project and its `state/` directory between sessions. Start the paired rehearsal with [the integration gate](#first-integration-test).

| Workshop | Start here | Finish with |
| --- | --- | --- |
| Optimize AI Inference Cost and Performance with LiteLLM on OCI | [Lab 1 learner guide](01-model-routing/LAB.md) | A tested LiteLLM policy, serving traces, and the tool route checkpoint |
| Build AI Agents in Python with Oracle AI Database for RAG and Memory | [Lab 2 learner guide](02-rag-memory/LAB.md) | A learner-owned review URL calling the Python agent |

## First integration test

From this folder in a prepared reservation, start with the gateway running and the candidate policy active. Run these commands in sequence. The second command starts a separate Python process.

```bash
python -m advanced_track.lab1 export
python -m advanced_track.client state/handoff.json
```

Read the two trace IDs and confirm the actual OCI deployment and saved policy revision. Inspect the tool-call ID and all three simulation rows. The second model response should use those rows to recommend B. This first gate uses the canonical CSV for the real simulation lookup. Lab 2 repeats it with the Oracle SQL tool and retrieves the report with vector search. A local scripted-provider check is available as `python -m unittest discover -s tests -p test_handoff.py -v`.

## Sandbox preparation

Use the event reservation's existing region, compartment, model entitlement, identity, and Oracle AI Database 26ai. Prepare one private runtime and persistent `state/` per learner. Retain the sibling `shared/` and `foundation/02-aidp/files/engineering/` directories when staging the project. Reserve capacity and confirm any rates through the operator before opening it to attendees.

1. Install [gateway requirements](requirements-gateway.txt), [notebook and review service requirements](requirements-learner.txt), and [reference app requirements](requirements-reference-app.txt) in three Python 3.12 virtual environments. This retains the validated source gateway's LiteLLM pin and allows the Memory SDK and Streamlit environments to resolve their own Pillow and LiteLLM versions.
2. Apply [the schema](02-rag-memory/schema.sql) to a private application schema per reservation. Use distinct schema credentials so a notebook can only connect to its own data. Load the approved ONNX embedding model into that schema and supply its name and dimension. Set `AIEL_DB_USER`, `AIEL_DB_PASSWORD`, `AIEL_DB_DSN`, `AIEL_DB_EMBED_MODEL`, `AIEL_DB_EMBED_DIM`, `AIEL_MEMORY_STORE`, and `AIEL_LEARNER_ID` from the reservation. When using a wallet, also set `AIEL_DB_WALLET` and `AIEL_DB_WALLET_PASSWORD`. Run `python -m advanced_track.seed` once per reserved learner with the notebook environment. Provision SDK objects with the schema owner before handing out the workspace.
3. Fill in a private copy of [models.example.json](models.example.json) and set `AIEL_MODELS` to its path. Verify each on-demand model in the workshop region. The candidate capable and fallback deployments must both handle images and two-turn function calls. Supply verified regional token rates under each model's `rates` with `input`, `output` (USD per million), `date`, `url`, and `images_in_prompt_tokens` if applicable. Leave unverified prices or unsupported image accounting unknown. The OCI principal must be authorized for inference. The gateway defaults to instance principal and uses the refreshable signer pattern from the routing runtime.
4. Copy `01-model-routing/policy.starter.json` to private `state/active-policy.json`. Set `AIEL_POLICY` to that file, `AIEL_TRACE_DB` to a private file in the same reservation, and `AIEL_GATEWAY_KEY` to the reservation's unique credential. Run `python -m uvicorn advanced_track.gateway:create_app --factory --port 4000` in the gateway environment. Set `AIEL_GATEWAY_URL` and the credential in the attendee's notebook and reference app environments. Access should be limited to the reservation's authenticated boundary.
5. Start the learner reference app with `python -m streamlit run 01-model-routing/app.py` in the reference environment. Start a second facilitator instance with a prepared policy for the five-minute preview. Give learners both links. Keep the original WMS 12107 sample intact.
6. On the private review service set `AIEL_REVIEW_PRINCIPALS` to a protected JSON credential map from learner IDs to individual review passwords. Run `python -m uvicorn advanced_track.review_app:create_app --factory --port 8000` in the notebook environment. Put browser access behind the reservation's HTTPS endpoint and give learners their own credentials. Set `AIEL_REVIEW_URL` to that base URL. The app uses authenticated identity for every scoped read. Reopen through `/review?id=<id>`. Tech Trek can use `GET /api/reviews/<id>` with the same authenticated session.
7. Run the integration gate against the prepared route, then restore the starter policy ahead of Lab 1. Seed a separate recovery review per learner with `python -m advanced_track.pilot --recovery` after activating and exporting the recovery policy. Keep the resulting recovery review reference in that learner's state only. Pilot credentials are `AIEL_REVIEW_PASSWORD`, `AIEL_OTHER_LEARNER_ID`, and `AIEL_OTHER_REVIEW_PASSWORD`. Keep the second learner's credentials with the facilitator.
8. Use the [rehearsal checklist and checkpoint](SESSION_CHECKPOINT.md) to capture evidence and actual attendee time separately for each workshop.

The serving model examples require an entitlement and capability check in the actual reservation. [OCI model discovery](https://docs.oracle.com/en-us/iaas/Content/generative-ai/model-discovery.htm) · [LiteLLM routing](https://docs.litellm.ai/docs/routing) · [Oracle AI Agent Memory](https://docs.oracle.com/en/database/oracle/agent-memory/26.8/guide/get-started.html)
