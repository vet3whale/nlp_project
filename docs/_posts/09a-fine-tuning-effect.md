## Effect of fine-tuning

All three settings used the same 40 validation passages.

| Validation result | Untuned BART (zero-shot) | Untuned BART (one-shot) | Fine-tuned BART |
|---|---:|---:|---:|
| Exact match | 0/40 (0%) | 0/40 (0%) | **28/40 (70.0%)** |
| Positive | 0/32 | 0/32 | **20/32 (62.5%)** |
| Negative | 0/8 | 0/8 | **8/8 (100%)** |
| Invalid TSV | 40/40 | 40/40 | **0/40** |

<p class="goal-statement">Fine-tuning improved exact-match accuracy by <strong class="goal-highlight">70 percentage points</strong> on the validation set.</p>

<p class="small">One training example in the prompt did not improve untuned BART. These are validation results.</p>

<!-- notes -->
Sources: results/bart_validation_20261201T223134Z_a75b92/ and results/bart_oneshot_validation_20261201T223616Z_ae1004/. Metrics and prediction files agree. Shared fine-tuned and zero-shot prediction files are byte-identical across archives, as are their generation configurations. Both manifests identify the same selected checkpoint, model weight SHA-256 and validation-data SHA-256. The one-shot prompt uses training example index 18. Zero-shot and fine-tuned inputs use a 512-token cap, while one-shot allows 1024 tokens. All use eight beams, no sampling and up to 384 new tokens. The fine-tuned validation loss is 0.14101. Invalid outputs fail TSV parsing or structure checks. A 70-point gain over these untuned BART prompts does not establish a comparison with an instruction-tuned or API model. No held-out test results appear in these archives.
