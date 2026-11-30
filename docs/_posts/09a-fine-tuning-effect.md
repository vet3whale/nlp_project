## Effect of fine-tuning

All three settings used the same 40 validation passages.

| Validation result | Untuned BART (zero-shot) | Untuned BART (one-shot) | Fine-tuned BART |
|---|---:|---:|---:|
| Exact-match accuracy | 0/40 (0%) | 0/40 (0%) | **22/40 (55.0%)** |
| Invalid outputs | 40/40 | 40/40 | **12/40** |

<p class="goal-statement">Fine-tuning improved exact-match accuracy by <strong class="goal-highlight">55 percentage points</strong> on the validation set.</p>

<p class="small"><strong>2 Methods for Further Improvements:</strong></p>
<ol class="small">
  <li>Enforce the JSON schema during generation.</li>
  <li>Add specific training examples that teach the model to extract both bounds and distinguish units from conditions.</li>
</ol>

<!-- notes -->
Results come from comparison.csv and reload_comparison.json in the Notebook 03a archive bart_oneshot_validation_20261130T225921Z_665efa.zip. The one-shot prompt included one labeled training passage. The reloaded checkpoint reproduced the sweep's overall, positive, and negative validation accuracies and invalid-output count. Invalid outputs fail JSON parsing or the required schema.
