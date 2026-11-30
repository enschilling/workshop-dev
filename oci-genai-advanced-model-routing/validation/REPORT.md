# Workshop validation report

**Date:** November 29, 2026. Scope: one Sandbox variant, six labs, a planned 90-minute guided workshop.

The documentation, runtime source and deployment source are now supplied. See the [runtime execution record](RUNTIME.md) for seven passing tests, six synthetic-provider E2E cases, six native OCI operator-auth cases, preserved failures, browser observations and deployment blockers. This report does not certify VM principal identity, Oracle vector retrieval or event readiness.

`python validation/check_workshop.py` checks local links, manifest/schedule, required lab sections, fences/copy tags, JSON/Python parsing, SVG size and scenario arithmetic. `python validation/cost_example.py` validates the separate synthetic teaching example. These are distinct from runtime execution.

The earlier static preview verified the LiveLabs launcher, navigation, architecture image and economics content through the in-app browser after the agent-browser CLI failed. That observation predates the runtime source addition. No Pages publication is implied.

Current open gates and intended versus implemented scope are in [AUTHORING](../AUTHORING.md). No numeric readiness score or actual attendee completion time is assigned.
