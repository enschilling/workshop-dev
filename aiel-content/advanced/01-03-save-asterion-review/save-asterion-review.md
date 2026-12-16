# Workshop 1 Lab 3 — Follow the Graph and Save a Review

## Introduction

The app can follow the selected design to its component and current test plan in Oracle AI Database 26ai. Durable memory can supply the selected design to a fresh chat. The test plan supplies the engineering checks.

Estimated Time: 25 minutes.

### Objectives

- Traverse the property graph and compare fresh chats with recall enabled and disabled.

### Prerequisites

An Agent tools run that recommends B and the prepared 26ai evidence and memory store.

## Task 1: Inspect conversation state and the property graph

1. Select **Session**, click **Activate Session**, then **Ask in this chat**. Open **Evidence** and follow B → BRACKET-B → TP-B-01. Find the mounting inspection and leak test in the current plan.
2. Run **Property graph** in the notebook. Compare the two graph edges with the result in the browser. Run the same traversal for A to see how the absence of a linked plan appears. Identify where the active plan is checked against the graph result.

## Task 2: Save the decision and repeat the same question in fresh chats

1. Select **Memory** and click **Activate Memory**. The **Model routing** link now appears at the top for Workshop 2. Confirm that the agent selected B and click **Save decision**.
2. Run **Fresh chat · recall off** and **Fresh chat · recall on**. Both runs ask “Which inspections does the design we selected require?” in independent chats. Complete both runs to unlock **Review**. Open each result's Evidence and Execution trace. Confirm the same serving deployment, model settings, and question.
3. With recall off, the model should ask which design was selected. With recall on, verify that memory supplied B and the current plan supplied the mounting inspection and leak test. Inspect the fresh chat IDs in the notebook results if you are running the comparison there.

## Task 3: Reopen and keep the review

1. Select **Review**, click **Activate Review**, then **Reopen live review**. Verify the decision, graph path, and current plan. Open **Review link** and run it again in a fresh browser tab using your assigned Sandbox.
2. Keep the review link in private reservation notes. For the isolation check, open the same review ID against the facilitator's separate test learner app. Expect **Review not found**. Use the original learner app to reopen it again.
3. If the draft has expired, rerun **Agent tools** before saving. If the decision already has a review link, reopen it directly.

## Check your work

Your restored learner review contains B and cites TP-B-01. The separate learner app returns Review not found.

Continue to the [Workshop 2 divider](../02-00-workshop-transition/workshop-transition.md).

## Acknowledgements

This lab adapts WMS 12118 Python agent and memory exercises.
