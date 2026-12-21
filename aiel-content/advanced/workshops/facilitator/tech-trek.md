# Facilitator guide — Advanced Tech Trek

Keep this guide out of the Sandbox manifest. Use the learner guide for delivery. Share only the selected patch when someone needs recovery. No deployment to production is part of the challenge.

## Connect the welcome and close

Use the [two opening slides](../../00-overview/briefing/index.html) in either room. Spend one minute of the welcome on the pump observation and one on the two teams’ questions. Leave three minutes for access. Show only the supplied lap for the routing comparison. Foundation adds eight synthetic laps for context. The separate coolant chart tracks elapsed minutes against 108 °C.

Before class, check the [evidence reference](../../00-overview/files/asterion-evidence.pdf) against the preload output. Keep the answer key for after learners try the exercise. Confirm each continuing learner can access their own Launch configuration and state directory in the workspace. The Workshop 2 checkpoint summarizes the original artifacts. It grants no access and cannot restore a policy. Direct entrants use their prepared review.

At the [close](../../99-end-of-day-recap/end-of-day-recap.md), invite learners to choose a question for someone they’ll see later. No room change or live pairing is necessary. Ask what a faster review would be worth and what they would monitor to avoid missing checks.

## Prepare a private preview for each learner

1. Confirm an app lead, event OpenAI coding access for the whole class, authorized sample files and a fallback for participants without access. The assistant helps edit code. The existing OCI inference gateway serves the app.
2. Use the [Launch archive](../../01-02-build-asterion/files/asterion-launch.zip) from this revision. Follow its OPERATE.md and use the same provisioned Python environment and 26ai data as Workshop 1. In a learner-owned workspace, unpack the [Tech Trek add-on](../../03-01-review-baseline/files/tech-trek.zip) into the extracted `asterion-launch` directory. This adds `tech-trek/` beside `check_tool_route.py`. Do not replace the running Launch image or any learner state. Keep a clean copy. Check Python 3.12, FastAPI, Uvicorn, httpx, pypdf, oracledb, oracleagentmemory and the Launch imports. Supply Node.js 22 or later with the built-in test runner.
3. Inject the fixed learner ID, database and memory variables, wallet if needed, and scoped gateway URL and key using Workshop 1's notebook and Workshop 2's probe environment. Use a separate schema, account, writable directory and process per learner. Expose loopback port 8830 on its **own authenticated origin** at the root path, including /api and /ui. Enforce identity at the reservation proxy. Do not expose the workspace, local port or state directory publicly. Disable caching and redact paths containing review IDs. The server trusts that single identity. The separate review view reuses the Launch page, inspector, FastAPI review route and Journey.reopen. It offers no earlier stage or policy controls.
4. Label the resources **Tech Trek workspace** and **Tech Trek preview**. Continuing learners keep their own route profile and bind their original review link. Preserve the first two workshop tabs. The live server reads the bound ID at startup. Restart it after rebinding. A missing or invalid identity must fail closed.
5. For **direct entrants**, prepare an unused learner workspace with the same preloaded evidence, graph, memory and active LiteLLM tool deployment. Set the tested policy and provide the [Workshop 2 profile](../../02-03-review-routing/review-routing.md) under `state/route-profile.json`. In that workspace run the following once before class, with approved event inference capacity.

    ```bash
    python tech-trek/trek.py prepare
    python tech-trek/trek.py baseline
    ```

    Prepare saves an actual decision using the existing tool route and memory SDK and writes a private seed trace. It reuses an existing binding. Verify **B**, the seed request IDs in Logs and both cited sources. Label this resource **Prepared review**. Run the preview, check its authenticated URL, then stop the preview before the learner starts it. Never copy one learner’s ID, key or review to another. Reserve extra time for setup outside the 75 minutes.

6. Exercise two independent test workspaces. In the second, try to bind the first test review and verify rejection. Confirm a GET for the first review ID against the second learner’s authenticated preview returns **404**. Verify the first still opens. Run through both features on clean copies using both entry paths. Rehearse reload, reset, elapsed time and concurrent capacity. Confirm real serving models in Logs. The comparison checks the saved text policy for changes and the observed tool deployment. Check the actual text policy in LiteLLM separately.

## Delivery clock

| Minutes | What to coach |
| --- | --- |
| 0–8 | Open the private preview, editor and assistant. Confirm each person chooses one feature. |
| 8–18 | Establish the baseline. Recover missing profiles or bindings before editing. |
| 18–30 | Ask to see the failing assertion and expected behavior. |
| 30–50 | Review the diff. At minute 45 offer the fragment in Lab 2 or the test scaffold below. |
| 50–67 | Test edge cases, restore the plan, rerun the tool and compare Logs. |
| 67–70 | Pair demo of the change and one protected behavior. |
| 70–75 | Recap, save permitted artifacts and stop the preview. Operators close reservations. |

## Recovery and substitutions

- If the assistant is unavailable, give the learner just the appropriate failing test and proposed function below for manual review. Record the substitution. Ask why a guessed URL or cached inspection list would be unsafe.
- To reset only learner edits run `python tech-trek/work.py reset`. Refresh the page. For a damaged package unpack the clean add-on into the learner copy after saving their edits. Preserve `state/`. Verify the profile and resolve data drift before taking a new baseline.
- If the live reservation fails, stop the preview with Ctrl+C. Run `python tech-trek/trek.py demo` in the same folder and open **Reopen sample review**. This uses the sample CSV and PDF with simulated tools, storage and inference. The browser scenarios affect only the active response. Mark live inference, isolation, cost or any unverified checks pending. Stop demo before returning to serve.
- Application usage is two tool completions and one reopen per baseline or verification command. Additional browser reopens are separate. Inspect retries, fallbacks, unknown rates and token counts. Do not claim zero cost for a full reopen.

## Answer key

Append the chosen test to `tech-trek/my.test.mjs` and run it before editing the function. Replace only `present()` in `tech-trek/feature.mjs`. Leave the resolver intact. Require a learner explanation of the patch.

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

Run `python tech-trek/work.py links`. Verify both destination texts, changed IDs, wrong kinds and missing targets. Links must come from the authorized records in this response.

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

Run `python tech-trek/work.py alert`. Verify found, absent, unavailable and restored, including a stale list attached to a failed lookup. The decision and original citations remain visible. A restored lookup is a fresh found result.

## Sign-off

Retain only sanitized rehearsal findings outside learner materials. Record whether the actual reservation, OpenAI access, instructor fallback, class capacity and both 75-minute paths were rehearsed. The design follows the December 18 AI Experience Live Advanced planning brief, slide 6 and its speaker notes.
