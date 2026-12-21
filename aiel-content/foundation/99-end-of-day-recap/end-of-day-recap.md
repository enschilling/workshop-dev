# End-of-Day Recap

## Introduction

Trace the Asterion review from the original telemetry to the agent's answer. Check the evidence behind the sourcing decision and confirm the flow and endpoint you saved.

Estimated Time: 5 minutes, included in Workshop 3.

### Objectives

- Explain the observed lap and the Design B sourcing decision using their sources.
- Identify which document defines the checks and confirm you can find your saved agent artifacts.

### Prerequisites

Have your Workshop 3 view or tool and verified original and late-result outputs. If you attended the earlier workshops, bring your telemetry and agent evidence.

## Review your work

| Evidence | What you should be able to show |
| --- | --- |
| Observed lap | Your `AIEL_PUMP_LAPS` view and the agent's SQL trace show car `01` on lap 46 at 138 °C, 13 °C above the 125 °C limit. `ENG-RPT-01` records 3.2 bar pressure and 74 L/h flow. |
| Design B sourcing decision | `SIM-A` exceeds the limit at 112%. `SIM-B` and `SIM-C` qualify at 96% and 94%. B adds 0.4 kg compared with C's 1.1 kg. `SPEC-B` records `EC-204` sourcing approval. |
| Required checks | The agent identifies `BRACKET-B` as the revised mounting bracket and cites `TP-B-01` for the mounting inspection and leak test required for each completed kit. A kit-level record would show the outcome of each check. |
| Pre-release readiness | Your Workshop 3 view or tool reports two missing results and one recorded failure in the original snapshot. The late result resolves one missing check, and the reset restores the original result. |

## Check your saved artifacts

1. Save your Workshop 3 query or tool definition and verified results. Share one correction you made to the OpenAI suggestion and one way you could use this check at work.
2. If you completed Workshop 2, confirm that the saved link and endpoint belong to the same flow you [reopened and tested](../02-03-deploy-agent/deploy-agent.md#task-2-verify-the-saved-flow-and-endpoint). If either check is still pending, note it with the facilitator.
3. Follow the facilitator's instructions for retaining or ending the reservation after Tech Trek.

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
