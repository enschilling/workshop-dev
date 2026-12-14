# OCI rehearsal and screenshot run sheet

Estimated Time: 85–90 minutes of draft active work, plus service waits, preflight and evidence capture

### Objectives

- Verify the full attendee path and capture evidence for the draft.

Start with a fresh, preseeded reservation and an ordinary learner identity. Begin with an empty learner checkpoint and create the first Agent Flow by following the attendee guide. Record the region, date, test environment label and build revision. If the track will reuse a Session 1 reservation, verify that entry path separately. Keep raw endpoints and identifiers in the private rehearsal record.

| Stage | What to exercise | Pass evidence and screenshot to capture |
| --- | --- | --- |
| Environment | Open the catalog picker as the learner, select the scoped schema and attach AI Compute. | Picker shows AIEL_PUMP_LAPS and expected schema. Compute is active. |
| First SQL tool | Test get_pump_lap with ASTERION-R1, car 01 and lap 46. Try a lap without a fixture. | 138, 125, 13 for the real lap. Empty rows for the absent lap. Capture the valid tool test. |
| Agent Flow | Test each SQL tool and the RAG tool. Run both Playground questions through the connected flow. | Capture the four connected tools and the tool details that sourced the lap, the recommendation and TP-B-01. |
| Ontology | Open the deployed diagram as the learner and trace the part and both checks. | Capture Design B with BRACKET-B, Mounting inspection and Leak test. Compare both SQL rows to the retrieved TP-B-01 passage. |
| Simulation ontology | As the attendee, select the supported simulation table, create the ontology, inspect enrichment and deploy it. | Capture source selection, enrichment status and deployed status. Record active time and wait time separately. Confirm learner permissions. |
| Deep Insights | As the attendee, create a Deep Insights Agent against the ontology you deployed. Send the Thinking prompt in a fresh session and compare with SQL. | Capture the selected ontology, mode, prompt and result. Verify all three designs, sources, units and B's 0.7 kg advantage. Record any recovery path separately from successful learner authoring. |
| Deployment | Deploy the assigned flow and invoke its Chat endpoint with the assigned client. | Capture deployed status with endpoint identifiers redacted. Record authenticated result and compare it to the Playground answer. |
| Handoff | Initialize the fresh learner checkpoint and save the verified catalog, schema, view, editable flow and endpoint. For the track carryover path, verify existing matching fields survive the write. Reopen and redeploy the same agent in the Foundation Session 3 workflow. | The learner can edit the saved flow and invoke the same endpoint afterward. Have a second learner confirm access stays within their assigned scope. |
| Wrap | Walk the recovery path and record hands-on time, waits and any overlap by segment. | Use the observed times to identify adjustments needed for the 75-minute target. Keep the reservation intact through Foundation Session 3. The environment owner handles test-only teardown. |

Add screenshots after the corresponding step is verified. Keep them at or below 1180 px on the longest side. Use the tested UI labels, crop browser chrome, and redact names, OCI identifiers, credentials and endpoints as appropriate. Record the failure and recovery before changing lab instructions. Leave the publication draft labeled as pending live verification until this run passes.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
