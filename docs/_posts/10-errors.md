## Errors and limitations

**All 12 fine-tuned errors occur on positive validation passages.**

- Missing condition text, such as timing reference levels.
- Omitted requirements, including three header-only predictions.
- Extra bounds or duplicate rows, and `VDDIO` replaced by `VDD`.

- **Tokenizer limitations:** Switched from FLAN-T5-small after tokenizer checks found limitations for target symbols.

<p class="small">Both comparison runs reproduce the same predictions. Held-out test performance remains unknown.</p>

<!-- notes -->
Sources: results/bart_oneshot_validation_20261201T223616Z_ae1004/finetuned_bart_predictions.jsonl and notebooks/02_finetuning.ipynb. Zero-based validation indices 15, 16, 18 and 19 omit condition text. Indices 22, 24 and 36 return only the header despite positive gold requirements. Indices 11 and 13 add a bound and replace VDDIO with VDD, index 14 changes that unit, index 31 adds a bound, and index 33 duplicates a row. These are observations from these 12 failures, rather than a final test error taxonomy. Runtime setup fixes seeds and enables deterministic cuDNN settings. Shared prediction files are byte-identical across the two comparison archives. Repeated inference on the same exported weights does not establish reproducibility of independent training or across environments.
