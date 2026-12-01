# Four-model routing pilot

On December 1, 2026 the workshop VM served four answer models through one LiteLLM model group. Every request supplied the same four candidates. Qwen3-1.7B runs on the VM. Gemini 2.5 Flash-Lite, GPT-OSS-20B and GPT-OSS-120B use OCI Generative AI in Chicago through the VM instance principal.

The LiteLLM policy uses a workshop-authored plugin to apply explicit text rules. The Switchyard policy uses the installed native custom LLM classifier. Flash-Lite judges the request. Switchyard validates its target against four named groups and LiteLLM dispatches the answer. A Flash-Lite verdict can lead to a second Flash-Lite call. The fixed control uses GPT-OSS-120B for every answer.

## Live results

Four retail tasks, three input variants and three policies produced 36 matched runs. The first two variants were measured before adding the alternate-wording set. Policies ran in rotating order. Each cell had one sample. These tasks exercise stock formatting, supplier communication, extraction and constrained planning with supplied evidence. Lab 5 measures a different, multi-turn agent workload.

| Policy | Fixture checks passed | Median elapsed | Total USD | USD per pass |
|---|---:|---:|---:|---:|
| LiteLLM rules | 11/12 | 1.38 s | 0.000990 | 0.000090 |
| Switchyard classifier | 12/12 | 1.97 s | 0.001267 | 0.000106 |
| Fixed 120B | 11/12 | 1.04 s | 0.001369 | 0.000124 |

Both routing policies used all four answer models. The policies agreed on all eight initial assignments. For the supplier request written in Spanish and the extraction request phrased as a machine-readable object, the rules fell back to 120B. Switchyard selected Flash-Lite and 20B respectively. Switchyard selected each answer model three times. Its twelve classifier calls cost $0.000291 in model usage.

USD per pass includes every run, classifier tokens, answering tokens and the value of elapsed time on the shared VM at its configured hourly rate. The VM allocation is an estimate. The two Spanish misses in the matched sample used a nonbreaking hyphen in the shipment ID and otherwise communicated the intended arrival. A separate browser repetition of the Switchyard Spanish request reached Flash-Lite and produced “el 06”. It missed the explicit day-phrase check. Review the language independently.

The final rubric accepts Markdown emphasis around facts and numeric strings for transfer quantities and freight. Three original verdicts changed after review of the saved answers. Raw answer text and the superseded verdicts are retained. The benchmark excludes smoke checks and the final browser repetition.

## Run it

Use the workshop app image, its normal OCI instance-principal config, the existing local Qwen endpoint on port 18087, and the inventory-summary VM hourly rate. Set `four_model_portfolio` to `true` in that model configuration or set `RETAIL_FOUR_MODEL=1` in the application container environment. The app requires the inventory-summary configuration and matching GPT model IDs. Open **Four-model routing** in the signed-in control room. Each learner's results use a separate `portfolio.sqlite` alongside the guided database. Existing shared runtime budget reservations cover paid calls.

[Per-trial results](four-model-results.json) · [Switchyard custom multi-target routing](https://github.com/NVIDIA-NeMo/Switchyard/blob/main/docs/routing_algorithms/llm_classifier_routing.md#custom-multi-target-routing) · [OCI prices](https://www.oracle.com/cloud/price-list/)
