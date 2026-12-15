# Advanced paired validation checkpoint

**December 15, 2026 · Targeted local validation · Sandbox path.** Both attendee guides have 75-minute agendas. Actual participant durations are pending. The current pass ends with the written staging instructions for review. The environment setup, live rehearsal and screenshots are scheduled for a later pass.

| Gate | Evidence | Status |
| --- | --- | --- |
| A1 to fresh A2 client | Started here. The HTTP check launched a new Python process, loaded the policy, asked the shared question, executed the actual simulation CSV lookup and sent the result under the same tool-call ID. Both turns checked the gateway trace. | Local pass with scripted provider. Live OCI trace pending. |
| Baseline, policy and fallback | LiteLLM 1.102.0 moved the mass lookup to the efficient deployment on policy reload. The injected primary failure produced a completed fallback trace. The WMS 12107 Streamlit renderer opened with the Asterion chart. | Local pass with stubbed inference. Provider capabilities, quality, latency and regional rates pending. |
| Oracle retrieval and memory | Notebook structure and Python cells validated. The Agent Memory package installed and exposes the selected APIs. The source PDFs confirm ENG-RPT-01, B's supporting specification and TP-B-01 with both required checks. | Live vector retrieval, durable write and fresh-chat recall pending. |
| Tech Trek review | FastAPI checks exercised authenticated agent reads using a database test double. Owner read returned B. A second authenticated identity received 404. Found, absent and database-error states retained the decision sources. | Local pass. Reopening a live Oracle review and SDK isolation pending. |
| Timing and recovery | Both learner paths have timing markers. A local-tested recovery policy and a command to save a separate scoped recovery review are in staging. | Actual attendee timing and live recovery review pending. |

## Resume in the reservation

The PowerShell session had no AIEL reservation connection settings or local gateway/database listener. The prior WMS 12118 preview database belongs to a separate deployment. Local OCI configuration has multiple profiles with no identified Advanced target. No cloud resources were created, changed, or removed.

1. Use the assigned reservation. Confirm region, compartment, available OCI models, learner database, and approved rates. See [sandbox preparation](README.md#sandbox-preparation).
2. Before rehearsing either workshop, export the candidate route and run `python -m advanced_track.client state/handoff.json` as a fresh process. Keep `state/route-check.json` and verify both live trace IDs, revision, deployment, tool call and Design B continuation.
3. Rehearse [Lab 1](01-model-routing/LAB.md) from the starter policy. Keep the three run JSON files, exported policy, and the quality rubric. Record actual elapsed time, facilitator interventions and any usage gaps.
4. Rehearse [Lab 2](02-rag-memory/LAB.md) in the same reservation. Confirm Oracle report, simulation and current plan reads. Compare the recall-on and recall-off answers and fixed-model traces. Reopen the app URL in a fresh browser session. Run `python -m advanced_track.pilot` for API, plan, and second-identity checks. Verify a valid second identity receives 404 and has no matching SDK record.
5. Restore the recovery policy and repeat the fresh-client check. Seed and reopen the learner's separately saved recovery review. Retain the review URL and recovery references in the learner's private state.
6. Run `python -m advanced_track.lab1 elapsed` after both human walkthroughs. Record A1 and A2 durations against their budgets. Automation timing measures the backend rehearsal. Keep the reservation and authenticated review URL for Tech Trek.

## Source adaptations

WMS 12107's original ZIP and workshop remain in the source repo. The Asterion app uses a staged copy of its chat renderer, CSS and image helper. Its gateway follows the sibling runtime's LiteLLM plugin, OCI signer and attempt tracing. Learners edit example phrases or a similarity threshold. Lab 2 follows the WMS 12118 report retrieval, tool-call and explicit scoped memory progression in one notebook. The review calls the same Python agent class. Tech Trek authoring and the hackathon extension are deferred.
