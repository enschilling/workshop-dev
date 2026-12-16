# Workshop 2 Lab 2: Compare Durable Recall

## Introduction

Approve Design B using the engineering evidence. Compare two fresh conversations and follow the current test-plan requirements back to Oracle AI Database.

Estimated Time: 35 minutes

### Objectives

- Save the verified decision using Oracle AI Agent Memory and retain its evidence in the review.
- Hold inference settings fixed while testing durable recall.
- Identify the requirements in the current test-plan passage.

### Prerequisites

Complete Lab 1 in the assigned notebook. Keep the simulation results and report passage available, and use the provisioned Agent Memory store.

## Task 1: Verify and save the sourcing decision

1. In the notebook output, compare the simulation rows with the engineering evidence.

    | Design | Peak vs. limit | Added mass | Eligible |
    | --- | ---: | ---: | --- |
    | A | 112% | 0 kg | No |
    | B | 96% | +0.4 kg | Yes |
    | C | 94% | +1.1 kg | Yes |

2. Confirm the recommendation filters for eligibility before comparing mass. Confirm that `SPEC-B` records EC-204 sourcing approval.
3. In **Approve the sourcing decision**, confirm the selection and run the save cell once. Keep the returned review ID in your private workspace. The Agent Memory record stores the selected design and the review stores the supporting sources.

## Task 2: Compare two fresh conversations

1. In **Start two fresh chats**, read the shared question, “Which inspections does the design we selected require?”
2. Predict the recall-off answer and the recall-on answer. Run the comparison cell. Both runs start with empty chat history and use the same model, route revision, and generation settings.
3. Read both answers. Recall off should ask which design was selected. Recall on should identify B. Verify the serving model in both traces and inspect the returned `recalled_design` values.

## Task 3: Verify the current test plan

1. In **Inspect the current plan**, read the passage returned for B. Confirm the current source is `TP-B-01`.
2. Find both required checks in that passage: mounting inspection and leak test. Explain which information the memory record supplied and which information came from the plan.
3. Run the prepared absent-plan check for Design A. Verify the returned requirements list is empty. A lookup failure also leaves the checks list empty and reports the plan unavailable.

Continue to [Lab 3](../02-03-reopen-saved-review/reopen-saved-review.md).

## Acknowledgements

- AI Experience Live workshop team and Oracle LiveLabs.
