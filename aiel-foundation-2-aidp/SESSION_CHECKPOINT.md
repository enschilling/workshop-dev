# AIEL Foundation Lab 2 checkpoint

Estimated Time: 5 minutes to review

### Objectives

- Resume verification from the last completed workshop checkpoint.

**December 10, 2026 · WMS 12046 replacement draft**

The December 9 Developer Kickoff (slides 4–7 and 11), AI Builders Track Proposal (slides 2–5 and 10), and Foundation 2 Developer Kit (Build Brief, room integration, handoff contract and engineering fixtures) establish the event scope. The active learner route is the [Lab 2 guide](pilot-guide.md). Use the [facilitator guide](FACILITATOR.md) for provisioning, fallback, answers and evidence.

## Design decisions

- This workshop replaces WMS 12046 and reuses its Workbench build sequence. The Asterion draft starts with a freshly provisioned reservation and already-seeded data. A compatible Foundation Session 1 view is optional.
- Lab 2 creates the four-tool Agent Flow. A prepared ontology supplies the requirements walkthrough and a prepared Deep Insights Agent supplies the five-minute comparison. Foundation Session 3 extends the same deployed flow with a lookup against recorded kit checks.
- The lab draft uses the WMS source's Workbench parameter syntax. The developer kit uses Oracle binds in its shared SQL and supplies offline fixtures. Event tool bindings and the provisioned endpoint require a LiveLabs rehearsal.

## Local verification

Ran the developer kit's offline smoke check. Executed all three queries from the attendee guide against the kit fixtures after translating the Workbench parameters to named binds. The read-only facilitator SQL returned identical rows. Ran the kit's F1 and F2 checkpoint writes in sequence and confirmed the original schema, view, learner and case survived alongside the saved catalog, flow and endpoint. Checked local guide links and the 75-minute schedule.

The review draft includes the LiveLabs Sandbox entry point, all three manifest chapters, the three engineering PDFs, the ontology fixture, and SQL for an independent test schema. Verified manifest paths, LiveLabs loader markup, relative links and fragments, and the seed, view, three queries, and no-match cases in SQLite. These are static and fixture checks. LiveLabs rendering through GitHub Pages and the OCI attendee path require rehearsal. Use the [OCI rehearsal run sheet](OCI-REHEARSAL.md).

After the GitHub Pages review, the Sandbox manifest was aligned with the WMS 12046 navigation. It now includes Introduction, the common Get Started guide, four numbered labs, Workshop Recap and Need Help. The four lab estimates total 75 minutes. The workspace LiveLabs validator returned zero formatting errors. Static checks also confirmed menu targets, section and task structure, relative links, and unchanged SQL results after the split. The updated Pages build and the OCI run remain to be verified.

## Resume at the live room boundary

Stage the minimal Sandbox and rehearse with a fresh learner and an empty checkpoint. Confirm the event-region feature and role settings. Begin with the prepared view, then test SQL, retrieval, the guided demos, deployment and the first checkpoint write. For the track, verify carryover in both directions using a compatible Session 1 view and the Session 3 reopen and redeploy path. Record evidence and time each segment.


## Acknowledgements

- AIEL AI Builders Foundation workshop team
- Workbench workflow adapted from the WMS 12046 Construction Engineering workshop
