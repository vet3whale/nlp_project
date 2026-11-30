## Selected model validation results

Learning rate **9e-5**, a **20-epoch schedule**, and the lowest-loss checkpoint at **epoch 15**.

| Metric | Selected saved run |
|---|---:|
| Overall accuracy | **23/40 (57.5%)** |
| Positive accuracy | 17/32 (53.1%) |
| Negative accuracy | 6/8 (75.0%) |
| Invalid outputs | 8/40 |
| Validation loss | 0.1719 |

<p class="notice">This model is fixed for the remaining comparisons. These are validation results, not test results.</p>

<!-- notes -->
Source: results/selected_bart_2026-11-30/validation_metrics.csv and trainer_state.json, supplied in drive-download-20261130T155945Z-1-001.zip. Checkpoint: ./sweep_runs/lr9e-05_ep20/checkpoint-255. The user selected this run on 30 November 2026. Earlier runs achieved 65% and 37.5%, but those scores belong to different checkpoints. Reloaded inference has not yet been verified. The selected checkpoint's logs end at epoch 15 and do not establish that training stopped at epoch 15. Run-to-run variability remains a limitation.
