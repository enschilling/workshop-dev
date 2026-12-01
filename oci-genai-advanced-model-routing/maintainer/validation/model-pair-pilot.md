# SH-204 model-pair pilot

December 1, 2026. Two normal SH-204 tasks and two first-inventory-read recovery tasks per policy and pair. Each task ran the workshop agent to completion or its existing limit. All three pairs used the same fictional fixtures, prompts, five-tool evidence requirement, automatic grader and Switchyard threshold of 0.30. Each pair ran serially, with the policy order rotated. Pairs ran concurrently on the same VM.

## Results

| Efficient / capable pair | Policy | Normal passed | Recovery passed | All passed | Model calls | Model USD, all tasks | USD per pass | Median task latency |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| GPT-OSS-20B / GPT-OSS-120B | Fixed efficient | 2/2 | 1/2 | 3/4 | 30 | $0.005769 | $0.001923 | 7.9 s |
| GPT-OSS-20B / GPT-OSS-120B | Fixed capable | 2/2 | 2/2 | 4/4 | 27 | $0.006960 | $0.001740 | 12.9 s |
| GPT-OSS-20B / GPT-OSS-120B | Trained | 2/2 | 1/2 | 3/4 | 31 | $0.007251 | $0.002417 | 15.1 s |
| GPT-OSS-20B / GPT-OSS-120B | Switchyard | 2/2 | 1/2 | 3/4 | 29 | $0.007364 | $0.002455 | 14.8 s |
| Gemini 2.5 Flash-Lite / Flash | Fixed efficient | 1/2 | 1/2 | 2/4 | 10 | $0.001553 | $0.000777 | 3.1 s |
| Gemini 2.5 Flash-Lite / Flash | Fixed capable | 2/2 | 2/2 | 4/4 | 18 | $0.031098 | $0.007775 | 17.7 s |
| Gemini 2.5 Flash-Lite / Flash | Trained | 1/2 | 0/2 | 1/4 | 14 | $0.001831 | $0.001831 | 2.7 s |
| Gemini 2.5 Flash-Lite / Flash | Switchyard | 1/2 | 2/2 | 3/4 | 11 | $0.029742 | $0.009914 | 11.9 s |
| Gemini 2.5 Flash-Lite / GPT-OSS-120B | Fixed efficient | 1/2 | 1/2 | 2/4 | 12 | $0.001965 | $0.000983 | 3.5 s |
| Gemini 2.5 Flash-Lite / GPT-OSS-120B | Fixed capable | 2/2 | 2/2 | 4/4 | 27 | $0.007070 | $0.001767 | 13.2 s |
| Gemini 2.5 Flash-Lite / GPT-OSS-120B | Trained | 1/2 | 1/2 | 2/4 | 11 | $0.002186 | $0.001093 | 2.4 s |
| Gemini 2.5 Flash-Lite / GPT-OSS-120B | Switchyard | 2/2 | 1/2 | 3/4 | 16 | $0.003998 | $0.001333 | 7.1 s |

## What the model change bought

Switchyard passed three of four tasks with each pair. Flash-Lite paired with GPT-OSS-120B reduced model cost per pass by 46% relative to the original Switchyard pair and reduced median latency from 14.8 to 7.1 seconds. In the mixed-pair tests, trained routing and fixed Flash-Lite each passed two of four. Fixed GPT-OSS-120B passed all four at $0.001767 per pass. One mixed-pair Switchyard recovery exhausted the eight model calls allowed by the workshop. The all-Gemini Switchyard policy passed both recoveries, but it had the highest cost per pass. Its normal-task miss failed the assumptions check.

The 48 measured tasks used $0.106785 of estimated model usage. The sum includes every model attempt from those trials. Preliminary local operator tests and the separate interactive learner check are excluded. The local comparison encountered a gateway rate limit. The measured VM harness paced trials before starting a task. The guided Lab 5 comparison responses matched before and after the pilot.

## Interpreting the sample

Cost per pass divides model cost across all four tasks, including failures, by the number passing. Model cost uses actual token counts and USD list rates. Gemini output includes separately counted thinking tokens. End-to-end latency includes gateway, tools, retries and grading. It excludes pauses between benchmark tasks. Shared VM, storage and network charges are outside the per-task model totals.

The two case types reuse one shipment and one grading rubric. Four tasks per policy provide a demonstration of observed behavior. Production decisions require a larger, representative workload. The trained classifier uses its workshop training labels and has no calibration on these Gemini pairs. Each Switchyard invocation chooses between the two models named for that pair.

## Reproduce

From the workshop runtime with its dependencies installed, supply an existing live model config, protected participant files and a private output directory. The script launches the same application and LiteLLM gateway on two consecutive loopback ports. Use a different base port for each pair. Each invocation starts a fresh isolated experiment.

```sh
python scripts/run_pair_pilot.py --pair mixed --config /config/models.json \
  --credentials /credentials --pilot-dir /pilot --data /app/data \
  --port 8100 --rounds 2 --serve
```

Pair options are `original`, `gemini` and `mixed`. The config can use the VM instance principal or explicit local operator-validation credentials. Target the region used by the actual available models. The VM trial used OCI Chicago inference. Open `/pilot` for the aggregate and follow the link to run the same pair interactively. The main learner ledger is separate.

[Per-task measurements](model-pair-trials.json) · [OCI price list](https://www.oracle.com/cloud/price-list/) · [Gemini output pricing](https://ai.google.dev/gemini-api/docs/pricing)
