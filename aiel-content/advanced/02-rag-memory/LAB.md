# Build AI Agents in Python with Oracle AI Database for RAG and Memory

Open [the combined notebook](Asterion.ipynb) in your reservation. Keep the `state/` folder from Lab 1. Use the notebook kernel prepared for Agent Memory. Run the cells in order.

| Minutes | Do and inspect |
| --- | --- |
| 0–8 | Start the clock, load the A1 checkpoint and make a fresh gateway call. Match the policy revision and actual serving deployment to the gateway trace. |
| 8–25 | Read the query in `Evidence.retrieve`. Check the report retriever assigned in the notebook and run the agent. Inspect the report passage and the A/B/C data from the assistant-requested SQL tool. Follow the tool-call ID into the continuation. |
| 25–35 | Check that A fails the limit, that B and C qualify, and that B adds less mass. Review the cited sources and approve Design B. |
| 35–50 | Launch two fresh chats with recall off and on. Both runs use the same model, settings and question. The first should ask which design. The second should recall B. Inspect the trace and verify that the model stayed fixed. |
| 50–60 | Trace the on result to TP-B-01. Check the mounting inspection and leak test against that passage. Query the prepared plan-absent case and inspect its empty checks. |
| 60–70 | Save and open your review URL. Sign in as yourself. Reload the same URL in a fresh session and verify design, sources and current test plan. |
| 70–75 | Have the facilitator try your URL using the second learner's credentials and observe the scoped 404. Reopen the recovery review if required and mark the end time. |

If the A1 policy revision is unavailable, restore the matching recovery policy and rerun the fresh-client check before continuing. If you need the recovery review during the app exercise, open the URL from `state/recovery-review.json`. The facilitator has provisioned that record under your own account. +[char]96`state/review.json` and the live app for Tech Trek.
