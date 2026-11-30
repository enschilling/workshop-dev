# VM workshop checkpoint â€” November 29, 2026

Harbor Retail standalone workshop, one Sandbox variant and a 90-minute planning allocation. Core required technologies are embedded LiteLLM, the historical-outcome classifier comparison and native NVIDIA NeMo Switchyard.

**Deployed and verified:** dedicated OCI A1 VM, 1 OCPU/8 GB/50 GB boot, new NSG/SSH key, exact single-VM dynamic group and compartment GenAI policy. User approved $25/day and subsequently the current-operator /32 SSH addition. Helper assets and shared networking are unchanged. App and gateway are healthy, non-root, read-only, and listen only on VM loopback. Private state/credentials remain outside the repository.

Real VM principal and forced automatic token refresh passed. Six normal/recovery HTTP cases passed across all three policies (42 calls, calculated $0.00904404). Browser login/native request, trace/cost, matched economics, history selectors and session/data persistence across container recreation were verified. Ten regression tests passed. See [execution evidence](validation/RUNTIME.md) and machine records; preserved operator failures are separate from VM evidence.

Private operator endpoint is accessed over the existing SSH tunnel at `http://127.0.0.1:8786`. The browser tab is left authenticated for review. Do not expose app/gateway ports or put host/OCI IDs/keys/access files in Git. Resume on the same saved VM; do not provision a duplicate.

VM shutdown remains scheduled **November 30, 2026, 8:22 PM PST**. Configured model allowance $2/day, infrastructure planning allowance $1/day; these are not an OCI billing cap. Stopped boot storage/IAM persist until scoped teardown. No cleanup/commit/push performed.

Open event gates: Oracle 26ai/vector retrieval and memory (runtime is explicitly fixture-lexical), event HTTPS, published immutable image, full logout/reboot persistence, natural-expiry soak, two-participant VM check, repeated human quality/cost benchmarking and timed attendee pilot. No extra account or lingering was enabled after the optional script was rejected; existing credentials were preserved. Current pilot uses the approved operator SSH path.

## Attendee cleanup

Learner path reduced to introduction + six labs + worksheet. Worksheet moved to `worksheet/worksheet.md`; reference/facilitator/authoring/checkpoint/validation material moved under `maintainer/` and removed from learner links/navigation. Event-specific references and draft/release commentary removed from learner text. Six live-app screenshots added beside the relevant tasks. Core instructions repaired for actual controls, lexical grounding and matched economics; no tools-off cohort contamination. Runtime code and cloud deployment unchanged.

Validation commands now start with `python maintainer/validation/check_workshop.py`; path roots were updated after the move. Eight attendee MD pages and eight instruction images passed HTTP checks; browser navigation and worksheet verified. Local attendee preview: http://127.0.0.1:8890/workshops/sandbox/ . No Git commit or push performed.
