# Help and Troubleshooting

Use your event facilitator/support channel. This authoring draft has no assigned public support mailbox. Keep key values, private URLs, tenant identifiers and personal data out of shared screenshots and issue reports.

| Symptom | Check / recovery |
| --- | --- |
| LiveLabs page blank | Serve over HTTP/HTTPS, inspect browser console/network and verify common Redwood JS/CSS loads; `file://` is unsuitable |
| Guide displays source or 404 | Check Pages branch/root, repository `.nojekyll`, folder case and manifest-relative paths |
| Navigation opens wrong lab | Compare query value with manifest tutorial index; refresh after manifest changes |
| Runtime bundle/image missing | Stop live execution; application packaging is an open release gate, not a cloud-login problem |
| VM command unavailable | Verify assigned prepared host and image; do not install a new runtime during class |
| Healthy app but no model response | Correlate the real inference call; liveness does not prove signing/IAM/model access |
| 401/403 from model path | Operator checks identity signer/refresh, dynamic group/policies, endpoint region and group scope |
| 429 | Respect cooldown and inspect participant/provider limits; do not rotate keys to evade controls |
| No retrieval matches | Confirm document version/index readiness, embedding dimensions/model and server-side scope |
| Arithmetic differs | Recheck start-of-day arrivals, six-day demand horizon and all donor commitments |
| Switchyard mode disabled | Core release gate failed; record the checkpoint incomplete and use labeled evidence for discussion, not a replacement-policy pass |
| Different route than expected | Read decision source, model capability, requested group and fallback count; do not alter prompts to force a pass |
| Trace updates only at end | Check streaming/proxy buffering and gateway-hook timing; mark late observations honestly |
| Duplicate trace/cost after reconnect | Stable event IDs and replay deduplication are implementation requirements |
| Total lacks input usage | Show partial/unknown; source streamed paths have known reporting limitations |
| Savings looks implausible | Verify units, price date, failed attempts, router/judge overhead, baseline match and task quality |
| Another participant's records visible | Stop sharing/exporting evidence; report authorization failure; don't rely on prompt edits |
| Cleanup uncertain | Keep evidence and ask owner; don't delete shared VM/database/volumes |

## Evidence for an issue

Record lab/task, source/config revision, sanitized run/attempt ID, expected versus actual behavior, status/usage coverage and timestamp. Include a cropped, redacted screenshot only if it explains the issue. Runtime operators inspect private logs separately; never export raw authorization headers.

## Recovery path

If a live request blocks for two minutes, move to a labeled pilot trace and let a helper investigate. A whole-class outage becomes an evidence walkthrough plus the offline arithmetic exercise; it is not a passed cloud lab. Retain both failed and successful attempts. Avoid repeated paid calls without a diagnostic reason.

## Documentation review versus event readiness

The current package can be evaluated on GitHub Pages. It cannot by itself deploy the retail application: see Authoring and Release Gates in the navigation. Page-rendering success is independent of model, identity, RAG and dashboard acceptance.
