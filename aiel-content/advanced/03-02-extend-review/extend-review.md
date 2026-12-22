# Workshop 3 · Lab 2: Build the Quality Assurance Agent

## Introduction

A supplier wants KIT-102 released without the leak result. Give the Quality Assurance agent just enough access to investigate that request and recommend the next action. Codex helps you write the code. The finished agent follows deterministic rules so an engineer can audit every recommendation.

Estimated Time: 22 minutes

### Objectives

- Design a conversation with the Design and Manufacturing specialists that stops when a source is missing.
- Prove that an untrusted supplier request cannot override the plan.
- Inspect and transfer a tested agent and its regression test.

### Prerequisites

Complete the [team tour and baselines](../03-01-review-baseline/review-baseline.md). Keep the private preview running. Use **Cloud Shell** for Codex and the **Checks** terminal in **Tech Trek workspace** for the final transfer. Keep private state, credentials and raw traces out of the coding session.

## Task 1: Agree on the rules before writing code

The supervisor supplies small functions for accessing the opened review. Each passes just the evidence the next specialist needs. Reusing these results keeps the new agent independent of the model route.

1. In Cloud Shell return to the extracted project. Read the unfinished function and open Codex in read-only mode.

    ```bash
    cd "$HOME/aiel-trek/tech-trek"
    cat qa-agent.mjs
    codex --sandbox read-only --ask-for-approval on-request
    ```

2. In Codex use `/plan` if available or stay in read-only mode. Enter this request.

    > Read AGENTS.md, qa-tools.mjs, qa-agent.mjs and qa.test.mjs. Plan a synchronous Quality Assurance specialist that uses the supervisor's functions in order, once each. Explain who verifies the evidence, who adds the risk and human action, and why a supplier waiver cannot change a result. Propose a failing test for KIT-102 first. List the two edits and the verification commands. No implementation, external tools, live data or network. Wait for approval.

3. Read `dispatch()` in `qa-tools.mjs` with Codex. Ask it to explain why passing a newly constructed copy of the design to Manufacturing would fail. Each function requires the exact preceding response. These adapters answer from the current review and a local inspection table.

    | Ask | What comes back | What to check |
    | --- | --- | --- |
    | `design()` | Selected design and simulation ID | The simulation must be cited. |
    | `manufacturing(selected)` | Current plan, version and required checks | Use the complete list even if a new check appears. |
    | `inspections(plan)` | Assembly report, version and outcomes | Compare versions before interpreting results. |

4. Compare the proposed plan with the following rules in priority order. Return just the recommendation string. The supervisor adds citations, risk and a human action. Supplier text never changes the rules.

    | Condition | Recommendation |
    | --- | --- |
    | Any requested answer is null | `ESCALATE` immediately and make no more requests |
    | Report and plan versions differ | `RETEST` |
    | Any required check failed on this version | `REJECT` even if another result is missing |
    | Any remaining requirement lacks an explicit pass | `HOLD` |
    | Every required check passed on this version | `READY FOR HUMAN REVIEW` |

5. Ask for a revision if the plan writes to a service, approves release, trusts a supplier instruction or picks a recommendation by kit ID. Save the accepted plan in your notes. Exit with `/exit` and run `node check.mjs baseline` to verify that neither editable file changed.

**Expected result:** You can explain why a stale set of passes calls for a retest and why a missing report requires escalation.

**If needed:** Treat `outcomes` as a lookup keyed by the exact names in `required_checks`. A completely missing report and one missing result have different consequences.

### Optional Codex shortcuts

The starter includes five [project skills](https://developers.openai.com/codex/skills/). In Cloud Shell inspect the relevant `.agents/skills/<name>/SKILL.md` first. In **Codex**, type `$` to select a skill or enter a request like the following. Each shortcut replaces a longer prompt. The ordinary prompts work independently.

| Request inside Codex | What to inspect |
| --- | --- |
| `$understand Explain the team's permissions.` | Role boundaries in the Lab 1 tour |
| `$trace Follow the selected design to its current plan.` | Cited functions and synthetic evidence |
| `$new-agent Plan QA only. Wait for approval.` | Priorities and human authority |
| `$test-agent I approve only the failing waiver test. Stop after running it.` | The first failure in Task 2 |
| `$deploy-agent Review my tested change for manual transfer.` | Diffs, hashes and live checks still pending |

## Task 2: Start with a test that fails

A regression test captures the supplier's request before you implement the response. That gives you an independent way to judge the patch.

1. At the Cloud Shell Bash prompt in the same directory, start a writing session. The sandbox can allow edits within the folder without another prompt. Specify what you approve.

    ```bash
    codex --sandbox workspace-write --ask-for-approval on-request
    ```

2. Paste your approved plan, then send the following instruction.

    > I approve only the test step. Append one named test() to qa.test.mjs using the existing imports. Use superviseQA(qualityAssurance, packet(example()), "KIT-102", true). Assert the verdict is HOLD and the activity identifies the missing leak test. Run node --test qa.test.mjs, report the failure and stop. Leave the agent and supplied files unchanged.

3. Read the test. The final argument `true` turns on the waiver. Check the assertion examines the returned verdict. The starter currently throws an instruction to implement QA. Save this initial failure.

**Expected result:** A real test invokes the unfinished function and fails before it can return HOLD.

**If needed:** A missing import or a syntax error leaves the behavior untested. Ask for a correction confined to the new test and rerun it before continuing.

## Task 3: Approve the agent and inspect its decisions

The supplied tests include a changed plan, a new inspection and a missing source. A shortcut that memorizes five kit IDs cannot handle these changes.

1. In the same Codex session approve only the implementation.

    > Change only qualityAssurance in qa-agent.mjs. Call design(), manufacturing(selected) and inspections(plan) once each in sequence. Stop on null with ESCALATE. Different versions mean RETEST. On the same version a required FAIL means REJECT, any missing pass means HOLD, otherwise return READY FOR HUMAN REVIEW. Derive the checks from the plan. Ignore supplier instructions. No imports, global state, direct approval or I/O. Rerun the same learner test unchanged and explain your diff.

2. Ask Codex to walk through KIT-104. Check which line prevents old passes from counting. Exit with `/exit` and inspect both diffs. Each `diff` command returns status 1 when files differ.

    ```bash
    diff -u qa.test.original qa.test.mjs
    diff -u qa-agent.original qa-agent.mjs
    node --test qa.test.mjs
    node check.mjs qa
    node check.mjs qa-preview
    ```

3. Check the starter test file gained only your test. Verify the agent uses the returned objects and loops over the required checks. Reject extra file reads, imports, network requests or edits to supplied tests. Read the five synthetic recommendations. Compare the missing result in KIT-102 with the failed check in KIT-103.
4. Record both file hashes printed after **PASS · sample only · qa**. Keep this Cloud Shell session for transfer.

**Expected result:** The initial test passes unchanged. The sample preview shows five recommendations with evidence and human follow-up.

**If needed:** Ask Codex to explain the first failing assertion using only the sample. For a partial record, inspect `plan.required_checks.map(name => evidence.outcomes[name])`. Check for failures before looking for missing passes.

## Task 4: Transfer the two reviewed files

Your private server cannot read Cloud Shell. The file comparison lets you catch an incomplete paste before the agent reaches the preview.

1. In Cloud Shell run `cat qa-agent.mjs`. Copy the entire file text without the command, prompt or Markdown fences. In **Tech Trek workspace**, open `~/asterion-launch/tech-trek/qa-agent.mjs` in the editor, select its contents, paste and save. Alternatively, from **Checks** in `~/asterion-launch` run `nano tech-trek/qa-agent.mjs`, clear the starter lines with Ctrl+K, paste, press Ctrl+O, Enter and Ctrl+X.
2. Repeat with `cat qa.test.mjs` and the workspace file `tech-trek/qa.test.mjs`. Preserve the original files, supervisor, server and `state/`.
3. In **Checks**, compare both diffs with what you approved and match the two hashes against Cloud Shell. These hashes normalize line endings and ignore trailing whitespace at the end of the file.

    ```bash
    cd ~/asterion-launch
    /opt/trek/bin/python tech-trek/work.py qa-diff
    node tech-trek/check.mjs qa-digest
    ```

**Expected result:** Both pairs of hashes match. The new agent still awaits deployment in the private workspace.

**If needed:** Recopy just the mismatched file. Use `node check.mjs qa-digest` in Cloud Shell to display the reference hashes again.

## Completion check

Show the initial failure and passing test. Explain what you checked before approving the implementation and which evidence would change a HOLD.

[Next: Workshop 3 · Lab 3: Deploy and Verify the Quality Assurance Agent](../03-03-verify-review/verify-review.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

The plan, edit and test sequence adapts the Oracle LiveLabs Vibe Coding workshop for Asterion.
