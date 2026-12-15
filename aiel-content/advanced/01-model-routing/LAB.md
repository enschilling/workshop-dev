# Optimize AI Inference Cost and Performance with LiteLLM on OCI

Use the prewarmed app and terminal in your reservation. Keep the project open for the next workshop. The active policy file and exported policy snapshot serve different purposes. Run the terminal commands from `advanced/`.

## 0–5 min · Explore the finished app

Start the clock with `python -m advanced_track.lab1 mark --label a1-start`. Open the facilitator's finished Asterion reference app. Try the chart or design request. Expand **Gateway trace** and find the serving model, policy revision, and request latency.

## 5–18 min · Record the fixed-model baseline

Choose the app or the equivalent terminal commands for your measured runs, then use that same method for both conditions. Open your learner reference app in **Baseline** mode. Send each of the three prepared requests. Record the answer, trace ID, client latency and estimated inference cost. Expect the same deployment for all three. The terminal equivalent below preserves results and full traces in `state/baseline.json`.

```bash
python -m advanced_track.lab1 baseline
```

## 18–38 min · Change the LiteLLM policy and rerun

Open `state/active-policy.json`. The LiteLLM plugin compares the current text request with `lookup_examples` using the `lookup_threshold`. Add an example such as `What is the added mass for Design B?` or lower the threshold to enable the lookup. Image and tool requests have a capability gate before the text rule can select the efficient deployment.

Save the file. The gateway reads the policy on the next request. In **Policy** mode send the same three requests, or run `python -m advanced_track.lab1 policy` to keep the measured run in `state/policy-run.json`. Confirm the revision changes, mass goes to the efficient model, and chart and design stay with the capable model. Use trace IDs and the served deployment to explain what the policy did.

## 38–52 min · Compare the runs

Use the actual trace data and this shared rubric. Give each result one point only if it satisfies the entire row.

| Request | Quality check |
| --- | --- |
| Pump chart | Reports 138 °C at lap 46 and the 125 °C limit |
| Added mass | Reports +0.4 kg for B |
| Sourcing | Excludes A at 112%. B and C qualify. Recommends B at +0.4 kg over C at +1.1 kg |

For each row, record `baseline quality / latency / estimated USD` and `policy quality / latency / estimated USD`. Keep missing rates or usage marked **Unknown**. Include any chargeable attempt in the completed-request estimate when you have its usage. Point to one routing rule you would keep based on the three measurements.

## 52–62 min · Recover from a controlled failure

Run `python -m advanced_track.lab1 fallback`. The gateway injects one failure before dispatching the primary image request. The next attempt sends the same image to the compatible fallback. Open `state/fallback.json` and identify the injected failure, completed deployment, answer and total latency. If the fallback cannot answer or the trace is missing, stop at the recovery checkpoint.

## 62–70 min · Export and test the route

```bash
python -m advanced_track.lab1 export
python -m advanced_track.client state/handoff.json
```

The second command creates a fresh client. Find both gateway trace IDs and match their policy revision to `state/handoff.json`. The simulation call should return all three rows and the next model turn should recommend B. Keep the tool call and both traces in the generated route-check.json evidence file. Keep `state/handoff.json` and `state/policy.json` together.

## 70–75 min · Recover and recap

If the policy becomes unusable, copy `01-model-routing/policy.recovery.json` into `state/active-policy.json`, export the restored policy, and repeat the tool-call check. At the end run `python -m advanced_track.lab1 mark --label a1-finish`. Take the saved handoff to [Lab 2](../02-rag-memory/LAB.md).
