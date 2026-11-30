# Workshop validation report

**Date:** November 29, 2026 (PST). Scope: standalone retail Sandbox variant, six labs, planned 90-minute guided workshop.

The app and gateway are deployed on the approved OCI ARM VM. [Runtime evidence](RUNTIME.md) records ten passing regression tests, six synthetic cases, six operator-auth OCI cases and six VM instance-principal cases, actual forced SDK refresh, healthy containers, browser trace/cost and persistence across image recreation. Earlier failures are retained with corrections.

This is targeted deployment/runtime verification, not a completed timed attendee event. Oracle 26ai vector retrieval and memory are not implemented; the runnable retriever is fixture-lexical. Registry publication, event HTTPS, two-participant VM checks, natural-expiry soak and full logout/reboot behavior remain separate gates.

`python maintainer/validation/check_workshop.py` checks local links, manifest/schedule, required sections, fences/copy tags, JSON/Python parsing, SVG size and scenario arithmetic. `python maintainer/validation/cost_example.py` validates only the separate synthetic teaching example. Actual VM screenshots are bounded and labeled as recorded pilot evidence.

No readiness score or measured attendee completion time is assigned. No Git commit, push or Pages publication was performed. Private resource/credential state remains outside the repository.

## Attendee structure and screenshots cleanup

The learner manifest now contains only the introduction, six labs and Learner Worksheet (eight entries). Reference pages, facilitator preparation, authoring/checkpoint material and validation evidence are grouped under `maintainer/`, with no links from learner pages to that area. The root README is learner-facing. Event-specific branding and authoring/release commentary were removed from the attendee path.

Six fresh screenshots were captured from the running VM app: environment, starting controls, retrieved policy, recommendation review, native Switchyard evidence and access denial. Existing recorded routing/economics evidence is retained. Images are cropped to the relevant UI, visually reviewed and bounded at 1180 pixels per dimension. These captures reuse completed live tasks; the additional model-access denial made zero inference calls. No cloud, app-code or deployment configuration changes were made.

Instructions now match the app's fixed-case controls, Inspect event details, automatic case/cohort economics and Export run JSON. The tools-off live step was removed to avoid mixing a different experiment into the comparison cohort. The grounded example explicitly teaches human review of an incorrect depletion-day assumption despite passing critical checks. The architecture illustration reflects lexical policy/CSV retrieval actually used by the app.

Local checks: eight attendee pages and eight instruction images returned HTTP 200; required lab structure, 90-minute allocation, local links and event-neutral audience boundaries passed. The browser verified the reduced menu, the preserved worksheet's three tables and loaded Lab 3 screenshots, with no captured warnings/errors. An overly strict visibility wait on the standard renderer's menu timed out; the following DOM/screenshot inspection confirmed the menu was open and contained no internal links.

See [machine checks](attendee-cleanup-checks.json). GitHub Pages publication is still performed by the maintainer.
