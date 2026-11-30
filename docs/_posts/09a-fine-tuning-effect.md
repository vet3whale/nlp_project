## Effect of fine-tuning

Both models were evaluated on the same 40 validation passages.

| Validation result | Untuned BART | Fine-tuned BART |
|---|---:|---:|
| Exact-match accuracy | 0/40 (0%) | **22/40 (55.0%)** |
| Invalid outputs | 40/40 | **12/40** |

<p class="goal-statement">Fine-tuning improved exact-match accuracy by <strong class="goal-highlight">55 percentage points</strong> on the validation set.</p>

<!-- notes -->
Source: Notebook 03 output archive bart_validation_20261130T223631Z_637f0c.zip, comparison.csv and reload_comparison.json. The reloaded checkpoint reproduced the sweep's overall, positive, and negative validation accuracies and invalid-output count. Invalid outputs fail JSON parsing or the required schema.
