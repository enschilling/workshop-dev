# End-of-Day Recap

## Introduction

The crew has two questions. Why should Asterion source Design B, and which completed kits still need attention? Use the evidence you saved to answer both. Explain where the agent helped and where a person needs to act.

Estimated Time: 3 minutes

This recap and the two-minute closing are included in Workshop 3’s 75 minutes.

### Objectives

- Connect the observed lap, sourcing decision, inspection requirements and missing or failed results to their sources.
- Locate your saved work, identify any pending checks and prepare to close the session.

### Prerequisites

Bring your Tech Trek query or tool definition and the original, late and reset results you obtained. If you completed earlier sessions, have your private checkpoint and agent evidence available. For a direct start, identify any prepared artifacts you used.

## Task 1: Trace the decision back to its sources

Use the same case and car throughout the explanation so your partner can check each claim.

1. Choose a row below and show your partner where you found the evidence. Distinguish a measured observation from a recommendation or a requirement. Use the links to revisit an earlier step if necessary.

    | Evidence | What to show |
    | --- | --- |
    | [Observed lap](../01-02-validate-lakehouse-data/validate-lakehouse-data.md) | `AIEL_PUMP_LAPS` and the SQL trace identify car `01` on lap 46 at 138 °C against the 125 °C limit. [ENG-RPT-01](../02-02-validate-evidence/files/ENG-RPT-01.pdf) records 3.2 bar and 74 L/h. The eight synthetic laps provide context for the transformation. |
    | [Design B recommendation](../01-03-recommend-design/recommend-design.md) | A exceeds the limit at 112%. B and C qualify at 96% and 94%. B adds 0.4 kg versus 1.1 kg for C. [SPEC-B](../02-02-validate-evidence/files/SPEC-B.pdf) records sourcing approval `EC-204`. |
    | [Required checks](../02-02-validate-evidence/validate-evidence.md) | The agent identifies `BRACKET-B`. [TP-B-01](../02-02-validate-evidence/files/TP-B-01.pdf) requires mounting inspection and leak test for every completed kit. |
    | [Kit readiness](../03-03-verify-and-reset/verify-and-reset.md) | In the original snapshot, two required results are absent. `LEAK-04` records a failure. The late mounting inspection resolves one absence. Reset restores the original evidence. |

2. Explain why the team can source Design B while engineering still needs to review `KIT-B-04`. Name the source that would change your answer about a missing check.

**Expected result:** You can defend the sourcing choice and direct the crew to the right record or person without approving release.

**If needed:** Use the supplied documents if your session is unavailable. Identify which claims still need confirmation in your own SQL or agent trace.

## Task 2: Confirm what you saved

Check your own work before leaving the reservation. Use the steps for the sessions you attended.

1. If you completed Workshop 1, locate `F1` in your private `checkpoint.json`. Check `foundation.schema` and `foundation.view` against your assigned schema and `AIEL_PUMP_LAPS`.
2. If you completed Workshop 2, locate `F2`. Check the catalog, editable flow reference and deployed endpoint against the values you [verified in Workshop 2](../02-03-deploy-agent/deploy-agent.md). The later AIDP readiness tool was exercised in Playground. Adding a tool there does not establish that the deployed endpoint includes it.
3. Locate your Tech Trek definition and the **Original**, **Late** and **Reset** results. Confirm you restored `aiel3_results`. For AIDP, keep the readiness trace and the original plan citation together.

**Expected result:** You know where to find your own artifacts and which were supplied or still need verification.

**If needed:** Record a missing checkpoint or pending test with the facilitator. Keep identifying details, links and credentials in the assigned workspace.

## Completion check

Point to the check that changed with the late result and the failure that remained. Identify which person should receive each follow-up.

[Next: Closing](../99-closing/closing.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live workshop team and Oracle LiveLabs.
