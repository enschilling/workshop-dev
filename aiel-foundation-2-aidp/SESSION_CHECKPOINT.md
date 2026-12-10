# AIEL Foundation Lab 2 checkpoint

**December 10, 2026 · Developer draft · WMS ID TBD**

The December 9 Developer Kickoff (slides 4–7 and 11), AI Builders Track Proposal (slides 2–5 and 10), and Foundation 2 Developer Kit (Build Brief, room integration, handoff contract and engineering fixtures) establish the event scope. The active learner route is the [Lab 2 guide](pilot-guide.md). Use the [facilitator guide](FACILITATOR.md) for provisioning, fallback, answers and evidence.

## Design decisions

- WMS 12046 is the Workbench build reference. The event story and fixtures follow Asterion Racing.
- Lab 2 creates the four-tool Agent Flow. A prepared ontology supplies the requirements walkthrough and a prepared Deep Insights Agent supplies the five-minute comparison. Lab 3 extends the same deployed flow with a lookup against recorded kit checks.
- The lab draft uses the WMS source's Workbench parameter syntax. The developer kit uses Oracle binds in its shared SQL and supplies offline fixtures. Event tool bindings and the provisioned endpoint require a LiveLabs rehearsal.

## Local verification

Ran the developer kit's offline smoke check. Executed all three queries from the attendee guide against the kit fixtures after translating the Workbench parameters to named binds. The read-only facilitator SQL returned identical rows. Ran the kit's F1 and F2 checkpoint writes in sequence and confirmed the original schema, view, learner and case survived alongside the saved catalog, flow and endpoint. Checked local guide links and the 75-minute schedule.

The review draft includes the LiveLabs Sandbox entry point, all three manifest chapters, the three engineering PDFs, the ontology fixture, and SQL for an independent test schema. Verified manifest paths, LiveLabs loader markup, relative links and fragments, and the seed, view, three queries, and no-match cases in SQLite. These are static and fixture checks. LiveLabs rendering through GitHub Pages and the OCI attendee path require rehearsal. Use the [OCI rehearsal run sheet](OCI-REHEARSAL.md).

## Resume at the live room boundary

Stage the Foundation room stack, confirm the event-region feature and role settings, and rehearse the assigned participant path in a fresh reservation. Begin with F1's view, then test the first AIDP SQL binding, tool retrieval, ontology and Deep Insights, deployment and F3's reopening and redeployment of the saved flow. Record evidence and time each segment. The detailed platform/UI behavior and January launch readiness remain pending live verification.
