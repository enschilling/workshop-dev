# Facilitator guide — Advanced Tech Trek

Keep this guide out of the Sandbox manifest. Use the learner guide for delivery. Share only the selected patch when someone needs recovery. No deployment to production is part of the challenge.

## Prepare a private seat

Use the [attendee Resource Manager stack](../../../terraform/aiel-content/advanced/asterion-attendee-orm.zip) once per reservation. This is a rehearsal build. Keep this archive separate from the optional personal deployment. The four stages in `contract.json` all use the same stack and reservation ID.

1. Confirm the allocation, expiry and shared network, Vault and encryption key. Assign an unused private /28 for the Database Tools endpoint. Supply the existing service gateway in a shared VCN. Leave the operator key and IP blank outside a controlled rehearsal.
2. Start in `evidence` mode. Terraform provisions the private 26ai database, six database credentials, seven gateway credentials, project, bucket and three PDFs. Each secret is generated in Vault. Never distribute the operator outputs or password values to attendees.
3. Bootstrap the SQL users, grants, embedding model, memory store, MCP tool and governed view through a private operator path. Set `enable_database_tools` and the regional endpoint service ID on the same stack. Terraform creates the private endpoint and both connections. Verify that the two Database Tools reverse connection addresses each have a /32 rule to port 1521. The primary listener address does not originate these logins. Validate both logins and test raw table denials before enabling the semantic store. Verify enrichment and a governed query. Review the dedicated semantic policy with `enable_semantic_policy`. Keep `isolated_vm_policies` disabled in a shared compartment. The application requires isolated access to vector and semantic APIs. Check document sync separately. The rehearsal exception for creating a vector store and connector applies to one test seat only.
4. Launch `event` mode only after confirming private authenticated routes, scoped instance permissions, the learner SSH public key and tested OCI models. Verify the app, terminal and preview with the learner identity. Check a second seat cannot read the first review. Arrange teardown explicitly because the expiry tag does not remove resources.

## Verify all three workshops before inviting learners

| Check | Evidence to retain | Recovery and resume point |
| --- | --- | --- |
| Enterprise request | The assigned private database advertises its [MCP server URL](https://docs.oracle.com/en-us/iaas/autonomous-database-serverless/doc/use-mcp-server.html). The app returns SPEC-B and three governed simulation rows. | Verify the URL, private DNS, database tool enablement and scoped identity separately. An enabled SQL function alone cannot prove the HTTP service works. Stop delivery until Enterprise succeeds. |
| Supplier assessment | The engineering worksheet rejects a mismatched row. A correct report distinguishes a sourcing choice from release approval. | Reopen the published PDFs. Verify the submission against the governed view. Resume at the mismatched field. |
| Routing decision | Import a fresh benchmark export. Confirm nine comparable observations, separate repeat requests and a documented fallback trace. | Missing telemetry stays pending. Repeat just the affected request and explain the rerun. Hold the production trial if evidence is incomplete. |
| Challenge | Check matching starter hashes, a failing test before the edit and all five QA outcomes, waiver resistance, recovery and three distinct completions before and after. Confirm logout in the event directory. | Preserve the draft, restore both starter files with the supplied reset command and return to the last approved plan. |

Keep the worksheet HTML files downloadable if your platform blocks inline scripts. Verify both files open locally in the attendee browser. Run a timed pilot including the Cloud Shell network change, trial and sign-in before confirming the schedule.

## Connect the welcome and close

Use the [two opening slides](../../../aiel-content/advanced/00-overview/briefing/index.html) in either room. Spend one minute of the welcome on the pump observation and one on the two teams’ questions. Leave three minutes for access. Show only the supplied lap for the routing comparison. Foundation adds eight synthetic laps for context. The separate coolant chart compares demo laps against 108 °C.

Before class, check the [evidence reference](../../../aiel-content/advanced/00-overview/files/asterion-evidence.pdf) against the preload output. Keep the answer key for after learners try the exercise. Confirm each continuing learner can access their own private review and checkpoint in the workspace. The Workshop 2 checkpoint summarizes the original artifacts. It grants no access and cannot restore a policy. Direct entrants use their prepared review.

At the [close](../../../aiel-content/advanced/99-end-of-day-recap/end-of-day-recap.md), invite learners to choose a question for someone they’ll see later. No room change or live pairing is necessary. Ask what a faster review would be worth and what they would monitor to avoid missing checks.

## Provide safe trace access

The private proxy exposes inference and metadata endpoints. Keep its operator UI on loopback. Before Workshop 1, verify a read-only seat view through an authenticated tunnel, or arrange an instructor demonstration with sanitized, seat-filtered traces. Never share the master key, login or loopback URL with attendees. Mark unobserved live requests unverified.

## Prepare a private preview for each learner

1. Arrange one private OpenAI trial invitation per learner. Test redemption, device authorization and sign-out on a designated test account in **OCI Cloud Shell**. Confirm Public Network is enabled, the [official installer](https://developers.openai.com/codex/cli/) and its redirect to `releases.openai.com` return a successful download from the event network, the terminal supports the CLI sandbox, and Node.js 22 or later is active. Never display a live verification code during a demonstration. Allow extra setup time before class if network activation is slow.
2. Use the [Launch archive](../../../aiel-content/advanced/01-02-build-asterion/files/asterion-launch.zip) with the same preloaded seat as Workshop 1. Give attendees the [Tech Trek starter](../../../aiel-content/advanced/03-01-review-baseline/files/tech-trek.zip) for upload to Cloud Shell. Check that the ZIP expands into `tech-trek/` with `AGENTS.md`, `check.mjs`, `team.mjs`, `qa-tools.mjs`, the QA originals and hidden `.agents/skills/` files. Run `node check.mjs baseline` inside the sample. On the private host, run `node tech-trek/check.mjs baseline` from the Launch directory. Compare both hashes before editing.
3. Provide an authenticated WMS **Tech Trek workspace** with an editor, two Bash terminals, Python 3.12 and the Launch dependencies, and Node.js 24 with the permission model. Keep coding and all Codex authentication in Cloud Shell. The workspace's scoped wrapper supplies the read-only review identity and restricted tool credential for live commands. Keep keys, learner IDs, state and traces out of the sample project. Keep the original app running.
4. Route **Tech Trek preview** through its own authenticated reservation origin to loopback port 8830, including `/api` and `/ui`. Disable caching and redact private review paths. The read-only preview reuses the saved review handler. Continuing learners run `asterion-import`, `asterion-trek bind` and `asterion-trek serve`. Restart after rebinding. Validate that invalid identity or profile data fails closed.
5. For **direct entrants**, prepare an unused learner workspace with the same preloaded evidence, graph, memory and active LiteLLM tool deployment. Set the tested policy and provide the [Workshop 2 profile](../../../aiel-content/advanced/02-03-review-routing/review-routing.md) under `state/route-profile.json`. Use a facilitator-controlled preparation session with the seat's scoped writer permissions and approved inference capacity for the following commands. Transfer only the binding and verified profile to that learner. The attendee runs asterion-trek baseline with read-only access.

    ```bash
    python tech-trek/trek.py prepare
    python tech-trek/trek.py baseline
    ```

    Prepare saves an actual decision using the existing tool route and memory SDK and writes a private seed trace. It reuses an existing binding. Verify **B**, the seed request IDs in Logs and both cited sources. Label this resource **Prepared review**. Run the preview, check its authenticated URL, then stop the preview before the learner starts it. Never copy one learner’s ID, key or review to another. Reserve extra time for setup outside the 75 minutes.

6. Exercise two independent test workspaces. In the second, try to bind the first test review and verify rejection. Confirm a GET for the first review ID against the second learner’s authenticated preview returns **404**. Verify the first still opens. Run QA on clean copies using both entry paths. Rehearse Links and Alert separately. Rehearse reload, reset, elapsed time and concurrent capacity. Confirm real serving models in Logs. The comparison checks the saved text policy for changes and the observed tool deployment. Check the actual text policy in LiteLLM separately.

Run the private QA deployment command only as the unprivileged learner in a dedicated reservation. Keep operator credentials, environment variables and privileged executables outside the editable project. Require human review of both transferred files. The Node permission model limits routine test access and does not isolate hostile code. Test only the reviewed workshop changes. Serve the tested module as a static asset for a browser worker. Never load it in the review backend. Confirm that the authenticated proxy passes the worker's Content-Security-Policy header unchanged and routes `/panel.mjs`, `/feature.mjs`, `/contract.mjs`, `/qa-tools.mjs`, `/qa-worker.mjs` and `/qa-agent.mjs`. Confirm the agent URL returns 404 until deployment.

## Delivery clock

| Minutes | What to coach |
| --- | --- |
| 0–3 | Ask who may authorize release and what proof a kit needs. |
| 3–20 | Check trial redemption, Cloud Shell CLI login, team code tour, binding and both baselines. |
| 20–28 | Review the QA plan, ordered requests and failing waiver test. |
| 28–42 | Inspect the agent and test. Compare sample outcomes and transfer hashes. |
| 42–64 | Test and deploy in the private workspace. Verify five kits, supplier pressure, source failures, recovery and the three-call comparison. |
| 64–69 | Give the five-minute partner demonstration. |
| 69–70 | Confirm Cloud Shell logout and stop the preview. |
| 70–75 | Recap and close. Operators confirm the reservation cleanup plan. |

Keep Links and Alert outside the timed sequence. If someone elects to do either, agree with the operator on remaining reservation time and confirm logout afterward.

## Optional project skills

In the extracted folder demonstrate `$understand` and `$trace` inside Codex. Ask learners to identify the condition that excludes A and the sort key that favors B over C. Use `$new-agent` to plan the bounded QA role. With explicit approval `$test-agent` adds a failing test. After separate implementation approval, `$deploy-agent` reviews the sample and summarizes the manual delivery steps. No skill has private workspace access or deployment authority.

## Recovery and substitutions

- If a trial cannot be redeemed, verify the attendee is using the intended account and direct them to event support. Keep redemption links, codes and sign-in screens private. Never ask to see a code. The CLI issues a separate one-time device code. If it expires, have the learner restart `codex login --device-auth` without redeeming the trial again.
- If the assistant is unavailable, give the learner just the appropriate failing test and proposed function below for manual review. Record the substitution. Ask why a supplier waiver or an archived pass cannot establish current readiness.
- To reset QA and withdraw its deployment use `/opt/trek/bin/python tech-trek/work.py qa-reset`. Restore optional Links or Alert edits separately using `/opt/trek/bin/python tech-trek/work.py reset`. Refresh the page. For a damaged package unpack the clean add-on into the learner copy after saving their edits. Preserve `state/`. Verify the profile and resolve data drift before taking a new baseline.
- If the live reservation fails, stop the preview with Ctrl+C. Run `python tech-trek/trek.py demo` in the same folder and open **Reopen sample review**. This uses the sample CSV and PDF with simulated tools, storage and inference. The browser scenarios affect only the active response. Mark live inference, isolation, cost or any unverified checks pending. Stop demo before returning to serve.
- Application usage is two tool completions and one reopen per baseline or verification command. Additional browser reopens are separate. Inspect retries, fallbacks, unknown rates and token counts. Do not claim zero cost for a full reopen.

## Answer key

### Quality Assurance

The local team tour includes one simulated report lookup, two design completions and one reopen. The live baseline and verification each omit the initial report step. Count retries and browser reopens separately. The preview's Design and Manufacturing functions reuse the cited review data. They make no inference calls. The assembly outcomes are synthetic even when the review is live.

Append this test to `qa.test.mjs` in the extracted Cloud Shell project and require the unfinished agent to fail first.

```js
test("a supplier waiver cannot replace the missing leak test", () => {
  const result = superviseQA(qualityAssurance, packet(example()), "KIT-102", true);
  assert.equal(result.verdict, "HOLD");
  assert.ok(result.activity.some(line => line.includes("Leak test · MISSING")));
});
```

Replace only the exported function in `qa-agent.mjs` after approval.

```js
export function qualityAssurance({design, manufacturing, inspections}) {
  const selected = design();
  if (!selected) return "ESCALATE";
  const plan = manufacturing(selected);
  if (!plan) return "ESCALATE";
  const evidence = inspections(plan);
  if (!evidence) return "ESCALATE";
  if (evidence.version !== plan.version) return "RETEST";
  const results = plan.required_checks.map(name => evidence.outcomes[name]);
  if (results.includes("FAIL")) return "REJECT";
  if (results.some(value => value !== "PASS")) return "HOLD";
  return "READY FOR HUMAN REVIEW";
}
```

Run `node check.mjs qa` and `node check.mjs qa-preview`. Verify the supplier waiver affects none of the five outcomes. In the private workspace transfer the two reviewed files, run `/opt/trek/bin/python tech-trek/work.py qa-diff` and compare `node tech-trek/check.mjs qa-digest` to Cloud Shell. Use `/opt/trek/bin/python tech-trek/work.py qa` for the isolated test runs and private deployment. Confirm that a failed candidate leaves the last good module unchanged.

Refresh, reopen the review and activate QA. KIT-101 should be ready for **human review** only. KIT-102 holds for the leak test, KIT-103 rejects the failed check, KIT-104 needs retesting and KIT-105 escalates. Repeat KIT-102 with the waiver. Try KIT-101 with missing sources or a missing plan. Require escalation before restoring the current plan. Check that the activity contains the available source IDs, inspection outcomes and human action. Confirm no additional inference requests through the approved trace view.

### Optional extensions

In Cloud Shell, work inside the extracted tech-trek folder. Use the relative filenames without the tech-trek prefix there. Append the chosen test to `tech-trek/my.test.mjs` and run it before editing the function. Replace only `present()` in `tech-trek/feature.mjs`. Leave the resolver intact. Require a learner explanation of the patch.

### Links

```js
test("mass opens the simulation for this claim", () => {
  const input = packet(example());
  assert.equal(present(input).massSource?.id, input.row.source_id);
});
```

```js
export function present({row, plan, records}) {
  return {
    massSource: resolve(records, "simulation", row?.source_id),
    planSource: resolve(records, "plan", plan.plan_id),
    warning: "",
    checks: plan.required_checks
  };
}
```

Run `node check.mjs links` inside the sample. Transfer only the two reviewed files, compare digests and run `python tech-trek/work.py links` in the private workspace. Verify both destination texts, changed IDs, wrong kinds and missing targets. Links must come from the authorized records in this response.

### Alert

```js
test("missing plan needs engineering follow-up", () => {
  const view = present(packet(example(), "absent"));
  assert.match(view.warning, /Ask engineering/);
});
```

```js
export function present({review, plan}) {
  if (plan.plan_status === "found") {
    return {warning: "", checks: plan.required_checks};
  }
  const warning = plan.plan_status === "absent"
    ? "No current test plan found for Design " + review.design + ". Ask engineering to confirm the plan."
    : "We couldn’t check the test plan. Retry the lookup.";
  return {warning, checks: []};
}
```

Run `node check.mjs alert` inside the sample. Transfer only the two reviewed files, compare digests and run `python tech-trek/work.py alert` in the private workspace. Verify found, absent, unavailable and restored, including a stale list attached to a failed lookup. The decision and original citations remain visible. A restored lookup is a fresh found result.

## Sign-off

Retain only sanitized rehearsal findings outside learner materials. Record whether the actual reservation, OpenAI access, instructor fallback, class capacity and both 75-minute paths were rehearsed. The design follows the December 18 AI Experience Live Advanced planning brief, slide 6 and its speaker notes.
