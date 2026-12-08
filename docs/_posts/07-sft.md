## SFT learns the target output

Train on a passage and its gold TSV, one token at a time.

- Objective: cross-entropy loss.
- Compare seven learning rates, then four training durations.
- Select using validation results.

| Selected setting | Value |
|---|---|
| Learning rate | 9e-5 |
| Training budget | 20 epochs |
| Validation exact match | 28/40 (70.0%) |

<p class="goal-statement"><strong class="goal-highlight">Zero invalid validation outputs</strong>, but 12 extraction errors remain.</p>

<!-- notes -->
Sources: report/final_report.docx, section 6.1; notebooks/02_finetuning.ipynb. Selected export bart-selected-20261201T030635Z from sweep_runs/lr9e-05_ep20/checkpoint-255. The 20 epochs are the configured budget, not a claim that the selected checkpoint is the final epoch. Within runs, checkpoint selection uses validation loss; runs rank by validation exact match, then positive accuracy and loss. Validation: 20/32 positives and 8/8 negatives.
