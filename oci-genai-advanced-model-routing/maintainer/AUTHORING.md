# Authoring status and release gates

The [runtime](../runtime/README.md) is implemented and deployed on the approved OCI ARM VM. Healthy non-root containers, native instance-principal inference, forced SDK refresh, six normal/recovery HTTP cases, browser trace/cost and persistence across image recreation are verified. Ten regression tests passed. Read the [execution record](validation/RUNTIME.md) for actual machine evidence, costs, failures and limits.

Completed: app/dashboard, real LiteLLM and native Switchyard, trained classifier comparison, scoped sessions/exports, read-only fixture tools, bounded evidence controller, durable SSE/attempt ledger, matched cost projections, source/dependency lock, ARM image build and VM deployment.

Still required before a full event release:

- Implement and validate Oracle AI Database 26ai / Lakehouse vector retrieval and DB authorization before presenting that backend as live. Current policy retrieval is explicitly lexical; persistent agent memory is absent.
- Publish a registry image by immutable digest, prepare event HTTPS/private handoffs, qualify full logout/reboot autostart and fresh cloud-init replay, and perform the natural-expiry soak. The current image is built locally on the pilot VM.
- Qualify two-participant VM isolation; the pilot retained its existing single account. Two-participant local HTTP isolation is verified separately.
- Run repeated/rotated quality and cost benchmarks, human prose review and the timed 90-minute attendee pilot. A passing route or critical arithmetic rubric does not certify all prose. Negative savings remain visible.

The guide is reviewable on GitHub Pages after the maintainer pushes it. No Git publication was performed. Preserve the private pilot resource ledger and the November 30, 8:22 PM PST shutdown schedule; stopping the VM does not delete storage or IAM.
