# Workshop 3 — Engineer Your AI Solution for Enterprise Deployment with OpenAI

## Introduction

The sourcing engineer has two questions. “Where did the extra 0.4 kg come from?” and “What happens if we can’t check the inspection plan?” Choose one question and improve the saved Asterion review. Use OpenAI for coding assistance. OCI Generative AI and Oracle AI Database 26ai continue to serve the agent.

Estimated Time: 8 minutes, including the briefing and workspace check. This starts the 75-minute Tech Trek.

### Objectives

- Open an editable copy of the review under your own learner identity.
- State one improvement and one behavior that must stay the same.

### Prerequisites

Basic Python and JavaScript familiarity, your assigned Sandbox, a terminal and editor, and the event’s OpenAI coding workspace. The facilitator supplies the prepared files and runtime.

## Task 1: Open the right review

1. Open the **Tech Trek workspace** in your reservation. Keep your original app tab open. In the terminal, open the extracted `asterion-launch` directory containing `check_tool_route.py`, `state/route-profile.json` and `tech-trek/trek.py`. Use this directory for all commands.
2. **Continuing from Workshop 2?** Keep your tested tool trace and saved route profile. Run the command below and paste your private **Review link** at the hidden prompt. The app checks the review against your learner identity.

    ```bash
    <copy>
    python tech-trek/trek.py bind
    </copy>
    ```

3. **Joining directly?** Skip the bind command. Use your assigned **Prepared review** workspace. It already has a saved decision, a tested route profile and a seed trace in `state/trek-seed.json`. You can start at the review without completing the earlier stages.
4. In either case, start the review server in terminal one. Leave it running. Open **Tech Trek preview** from your reservation and look for **Reservation · Saved review** and **Reopen live review**. Use a second terminal in the same directory for tests.

    ```bash
    <copy>
    python tech-trek/trek.py serve
    </copy>
    ```

If you continued from Workshop 2 and lost the link, paste the `review_id` from your private `state/advanced-checkpoint.json` at the same bind prompt. To reopen the review in a browser, append `?review=` and that ID to the recorded app URL. This opens the saved review only. Keep the original tab for journey progress and routing history.

If you have neither link nor checkpoint, recover the review in [Workshop 1 Lab 3](../01-03-save-asterion-review/save-asterion-review.md). Recover a missing profile in [Workshop 2 Lab 3](../02-03-review-routing/review-routing.md). For a missing starter or a direct-entry problem, ask the facilitator to restore your assigned workspace. Use only your own identity and records.

## Task 2: Choose one improvement

| Choose | What the engineer should be able to do |
| --- | --- |
| Source links | Open the simulation behind the mass claim and the passage behind the required checks. |
| Missing-plan alert | Distinguish an absent plan from a failed lookup and see the checks return after recovery. |

Open the event’s OpenAI workspace. Keep private review URLs, traces, credentials and reservation files out of prompts. If access fails, request a review patch from the facilitator and record that substitution.

## Check your work

You can open your preview and editor. Tell a partner which change you chose and why the saved decision must survive it.

Continue to [Lab 1](../03-01-review-baseline/review-baseline.md).

## Acknowledgements

This challenge builds on the Asterion Racing agent and routing workshops and the LiveLabs Vibe Coding exercise.
