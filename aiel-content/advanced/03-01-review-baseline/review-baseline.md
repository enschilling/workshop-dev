# Workshop 3 · Lab 1: Set Up Codex and Explore the Team

## Introduction

You will install Codex CLI in **OCI Cloud Shell** and sign in with the ChatGPT account from your trial. Codex works on a small sample project in Cloud Shell. Your private **Tech Trek workspace** runs the server and live checks against the same saved review as Workshop 2. Keeping the sample separate lets you discuss a defect without sharing a private trace.

Estimated Time: 17 minutes

### Objectives

- Install Codex CLI in OCI Cloud Shell and confirm device sign-in.
- Trace the evidence and limits of three specialist agents in the starter.
- Run the untouched starter checks and compare them with a three-completion live baseline.

### Prerequisites

Use your reservation, your **individual OpenAI trial invitation**, OCI Console access with Cloud Shell public networking, and your saved review and route profile or a facilitator-prepared review. Keep **View Login Info** available. You need a browser that can open the verification page and upload a small ZIP.

## Task 1: Redeem the trial and open Cloud Shell

Your trial establishes who can use Codex. The shell needs public access to reach OpenAI, and the sample tests need a recent Node.js runtime.

1. Open your individual trial link privately. If the event provided a redemption code, open the redemption page in your invitation and enter it there. Sign in or create the account you intend to use. Review the terms, confirm the account and complete activation. If you already redeemed the invitation, sign in with that same account.
2. In ChatGPT, open your profile, select **Settings** and then **Security**. Enable device code login for Codex if the control is available and your account requires it. For a managed workspace, ask event support if the setting is restricted.
3. In the assigned OCI Console, verify your region. Restore Cloud Shell or select **Developer tools → Cloud Shell** beside the region selector. Wait for the Bash prompt and select **Maximize**.

    ![The Developer tools menu contains Cloud Shell. Keep your assigned region.](images/oci-cloud-shell-menu.png)

4. Check **Network** in the shell toolbar. If it already shows **Public**, keep it. The active option can appear disabled. Otherwise, open the selector and choose **Public network** if permitted. Wait for the prompt to return and confirm **Public**. The OCI service network can limit access to the installer and sign-in page. This setting applies to the shell session and keeps your preview private.

    ![The network menu shows Public network already selected above OCI service network.](images/oci-public-network.gif)

5. Check the sample test runtime in Cloud Shell.

    ```bash
    node --version
    ```

    Use Node.js 22 or later. If you have an earlier version, run `nvm ls`. Select an installed version such as `nvm use 22`. If needed and permitted, run `nvm install 22` followed by `nvm use 22`. Check the version again.

**Expected result:** You can identify the account with trial access, see Public Network and confirm the Node version.

**If needed:** If the network option is unavailable, check [Cloud Shell networking](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/cloudshellintro_topic-Cloud_Shell_Networking.htm) with your facilitator. Leave network policies to the operator.

## Task 2: Install and authorize Codex CLI in Cloud Shell

The installer places the CLI in your Cloud Shell home directory. Device sign-in associates this terminal with the account you just activated.

1. In the Cloud Shell terminal, use the [OpenAI CLI installer](https://developers.openai.com/codex/cli/). The second line adds the executable directory to future Bash sessions. Run that line **once**. If you repeat the installation, skip the append when the same line is already in `~/.bashrc`.

    ```bash
    curl -fsSL https://chatgpt.com/codex/install.sh | sh
    echo 'export PATH="$HOME/.local/bin:$PATH"' >> ~/.bashrc
    source ~/.bashrc
    codex --version
    ```

    If the download times out or the version check fails, confirm **Public Network** is still active and retry the installer once. A redirect from `chatgpt.com` to `releases.openai.com` is part of the download. If it still fails, share only the host and error with your facilitator. Wait for a working version check before continuing to sign-in. Do not run a copy of the installer from another site.

2. Confirm a version is printed. Use a separate directory for the event login, outside the project. Keep this Cloud Shell tab open for all three labs.

    ```bash
    umask 077
    export CODEX_HOME="$HOME/.aiel-codex"
    codex login --device-auth
    ```

3. Open the verification URL printed by **your own** command in another browser tab. Confirm it is the OpenAI sign-in flow and that the displayed account matches your trial. Enter the one-time device code from your own terminal and approve the request. The invitation activates trial access. This second code authorizes the CLI session. Keep both out of screenshots and chat.
4. Return to Cloud Shell and wait for the login to finish. Check the active account type.

    ```bash
    codex login status
    ```

**Expected result:** The CLI reports an active ChatGPT login. Leave Codex installed only in Cloud Shell.

**If needed:** For an expired device code, cancel the pending command and repeat `codex login --device-auth`. Keep your original trial. If Cloud Shell reconnects, restore `export CODEX_HOME="$HOME/.aiel-codex"`, confirm the Node version and check login status again. See [device authentication](https://developers.openai.com/codex/auth/). Ask the facilitator for help privately if sign-in is blocked.

## Task 3: Upload and test the sample

Start from a clean source tree so you can distinguish a defect in the sample from an issue introduced by an edit.

1. Download the [Tech Trek starter ZIP](files/tech-trek.zip) to your browser's download folder. Keep it zipped. In Cloud Shell run `cd "$HOME"`. At the upper right of Cloud Shell, choose **Menu → Upload**, select `tech-trek.zip` and click **Upload**. Wait for the completion notice.

    ![Cloud Shell Menu shows Upload above File transfers.](images/oci-cloud-shell-upload.gif)

    In the upload dialog, check the filename before proceeding. Only the starter ZIP belongs here. Use **File transfers** to check the status if the notification disappears.

2. Extract a fresh copy. If you already have a folder named `aiel-trek`, choose a new folder name throughout the lab to preserve prior work.

    ```bash
    mkdir "$HOME/aiel-trek"
    unzip -n "$HOME/tech-trek.zip" -d "$HOME/aiel-trek"
    cd "$HOME/aiel-trek/tech-trek"
    ls -a
    ls .agents/skills
    node check.mjs baseline
    ```

3. Confirm you can see `AGENTS.md`, `team.mjs`, `qa-agent.mjs`, `qa.test.mjs`, `qa-tools.mjs`, `check.mjs` and five skill folders. The tests exercise the original inspection list, rejection of uncited rows and local rendering. Keep the two displayed file hashes to compare with the private workspace.

**Expected result:** The shell shows **PASS · sample only · baseline**. No live review was needed.

**If needed:** If the upload filename differs, use the exact name from `ls "$HOME"`. Check the [Cloud Shell file upload steps](https://docs.oracle.com/en-us/iaas/Content/API/Concepts/devcloudshellgettingstarted.htm). A missing hidden folder or helper means you should obtain the current event ZIP before editing.

## Task 4: Ask Codex to explain the three specialists

A transcript can sound convincing while hiding a missing source. Use the starter's copy of the team code to follow the values that actually cross each handoff.

1. In the extracted folder in Cloud Shell, read the project rules and run the supervisor with synthetic responses. The command calls `sampleTeam()`. It supplies local answers in place of the reservation API.

    ```bash
    cat AGENTS.md
    node --input-type=module -e "import {sampleTeam} from './team.mjs'; console.log(await sampleTeam())"
    codex --sandbox read-only --ask-for-approval on-request
    ```

2. Check that the project path ends in `aiel-trek/tech-trek` before accepting a trust prompt. Enter the following in Codex. Ask for the file locations so you can check the explanation.

    > Read AGENTS.md and team.mjs only. Walk me through supervise() and its three specialists. For each, show the function, allowed input, tool and result it passes on. Which evidence comes from the saved review and which facts must be checked again? Quote one short code fragment and explain it line by line. No edits or network requests.

3. Compare the answer with `selectDesign`. A exceeds the limit at 112%. Both B at 96% and C at 94% qualify. B adds 0.4 kg compared with C's 1.1 kg. Use a follow-up prompt to challenge the explanation.

    > Trace ENG-RPT-01 to SIM-B and BRACKET-B to TP-B-01 using sampleTeam(), selectDesign() and readPlan(). Why does B beat C? Where would a saved source mismatch stop the handoff? Show what Workshop 2's Balanced routing changes for the mass lookup. Which check would still run if the model changed? Stay read-only.

4. Find the version and required checks in the sample output. Ask one last question before designing a new role.

    > Compare team.mjs with qa-tools.mjs. Can a required check prove KIT-102 passed? Identify exactly what a fourth agent can ask Design and Manufacturing, the missing result and the decision that must stay with a human. Do not implement anything.

5. Record one function name, its input and one safeguard. Type `/exit` to return to Bash. The sample includes a report retrieval, two design completions and a reopen. The live comparison below starts at the design question, so it measures three completions.

**Expected result:** You can trace B to its simulation, the graph path to the current plan and the gap between that plan and an assembly's inspection record.

**If needed:** If Codex suggests opening a credential or a live review, decline the request. Refer to `sampleTeam()` for synthetic data. Ask the facilitator for the manual code tour if the CLI sandbox is unavailable.

## Task 5: Bind the original review in the private workspace

The private workspace checks review ownership and retrieves current evidence using its own scoped access. This is the only copy that feeds the live preview.

1. Return to **View Login Info**. Open **Tech Trek workspace** in a separate tab and open two Bash terminals there. Label them **Server** and **Checks** in your notes. Keep Cloud Shell separate. In both workspace terminals run `cd ~/asterion-launch`.
2. In **Checks**, run the following commands. Confirm the Python checks pass and the two hashes match the Cloud Shell starter. A mismatch means the two copies started with different files.

    ```bash
    /opt/trek/bin/python tech-trek/test_review.py
    node tech-trek/check.mjs baseline
    ```

3. If you have a **Prepared review**, go to step 4. Otherwise, in **Server**, run `asterion-import` and look for confirmation of the profile, tool check and checkpoint. Run `asterion-trek bind`, paste your private **Review link** at the hidden prompt and press Enter. Expect **Review bound to this workspace**. Keep that link in the reservation.
4. In **Server**, run `asterion-trek serve`. Leave this terminal running. Open **Tech Trek preview** from the reservation in a new tab. Use the authenticated link even if the server prints a loopback address.
5. Select **Reopen live review** and inspect **Evidence**. Find SIM-B at 96% and +0.4 kg, the bracket and TP-B-01. The reference shows a simulated review in the same panel.

   ![The original review displays B and the two required checks before QA deployment.](images/trek-original.png)

**Expected result:** The live review shows the saved choice and both inspections, with QA awaiting deployment.

**If needed:** If import fails, repeat **Verify and save route** on your original review in Workshop 2. Stop the server with Ctrl+C before rebinding. Ask the facilitator to confirm the prepared review if you joined directly.

## Task 6: Record a repeatable live baseline

Keep a before measurement for the same learner, route and review. It will help you distinguish extra inference from a change in answer length.

1. In **Checks**, run `asterion-trek baseline` once. Keep `state/trek-before.json` private. Repeating the command replaces the original measurement.
2. The first completion asks for simulation data. The second uses the returned rows. The third reopens the review. Record the deployment, three request identifiers, token counts and reported costs privately. Exclude your earlier browser reopen from this measurement.
3. Use the seat's approved read-only trace view or ask for a sanitized instructor check. Match the three calls to the tool deployment. Mark unobserved details and missing prices **unknown**.

**Expected result:** The live command prints **PASS**, B, SIM-B and TP-B-01. You have three completions for comparison after the edit.

**If needed:** Pause if the decision, evidence or deployment differs. A sample test cannot confirm live access. Ask the facilitator to check your identity and saved route.

## Completion check

Identify the Cloud Shell folder for code, the **Checks** terminal for live verification and the **Server** terminal serving your private preview. Keep the baseline and server intact.

[Next: Workshop 3 · Lab 2: Build the Quality Assurance Agent](../03-02-extend-review/extend-review.md)

## Acknowledgements

- **Author** — Oracle Lab Experience Team
- **Contributors** — Oracle Technical Engagement Services Team
- **Last Updated By/Date** — Eli Schilling, December 2026

AI Experience Live · Asterion workshop team. Setup follows Oracle Cloud Shell and OpenAI Codex CLI documentation. Cloud Shell captures by the Asterion workshop team.
