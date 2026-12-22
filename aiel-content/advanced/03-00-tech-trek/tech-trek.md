# Workshop 3 · Tech Trek Guided Challenge

## Introduction

The Race Engineer located the lap 46 failure. The Design Engineer chose B. The Manufacturing Engineer found a plan calling for two inspections. A supplier says the assembly can ship today. Has anyone seen both inspection results?

You have 75 minutes to investigate the existing team with Codex, add a Quality Assurance agent and demonstrate the decision you would hand to a release engineer. The last five minutes include the track recap and closing.

Estimated Time: 3 minutes

### Objectives

- Explain the gap between a required inspection and evidence that it passed.
- Define what a fourth specialist can request, recommend and leave to a human.

### Prerequisites

Have your private review link and verified route profile, or an individual prepared review. Locate your individual OpenAI trial invitation, OCI Cloud Shell with public networking and the authenticated **Tech Trek workspace** and **Tech Trek preview** in your reservation.

## Task 1: Set the decision boundary

A supplier may have every reason to ship quickly. An engineer needs evidence for the exact assembly and plan version.

1. Revisit your saved review. Identify the simulation for B and read the current requirements. The mounting inspection and leak test are separate checks. Write down what proof you would need to sign off on each.
2. Consider KIT-102. The mounting inspection passed and the supplier asks for a waiver. Predict what should happen if the leak result is missing. Compare that with a recorded failure.
3. Assign the investigation to **Quality Assurance**. It can ask Design for the selected simulation, ask Manufacturing for the plan and inspect synthetic assembly records. A human retains release authority even when every check passes.
4. Keep the original app open. Use Codex CLI only in **OCI Cloud Shell** with synthetic data. You will manually transfer two reviewed files into your **Tech Trek workspace**. The QA agent runs in your private preview browser after its tests pass.

**Expected result:** You can name the missing evidence, who should supply it and who makes the release decision.

**If needed:** Ask whether the words “perform a leak test” tell you the test passed. Direct entrants should confirm they have a prepared review in their own reservation.

## Completion check

Allow 17 minutes for setup and the guided code tour, 22 for the build and 28 for deployment and verification including a five-minute demo. Save Links and Alert for optional practice after the challenge.

[Next: Workshop 3 · Lab 1: Set Up Codex and Explore the Team](../03-01-review-baseline/review-baseline.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live · Advanced Tech Trek, based on the Asterion saved review.
