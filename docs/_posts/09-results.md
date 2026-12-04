## Hyperparameter sweep

Seven learning rates were screened at 20 epochs, then four epoch counts were tested at the winning rate.

| Learning rate | 3e-5 | 4e-5 | 5e-5 | 6e-5 | 7e-5 | 8e-5 | 9e-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validation accuracy | 45.0% | 55.0% | 62.5% | 57.5% | 37.5% | 50.0% | **70.0%** |

Fixed at **9e-5 LR**:

| Training epochs | 10 | 15 | 20 | 25 |
|---|---:|---:|---:|---:|
| Validation accuracy | 40.0% | 55.0% | **70.0%** | 47.5% |

<p>Selected configuration: <strong class="goal-highlight">9e-5 learning rate</strong> and <strong class="goal-highlight">20 training epochs</strong>. Reloaded checkpoint: <strong class="goal-highlight">28/40 correct (70.0%)</strong>.</p>

<!-- notes -->
Source for both sweep tables: latest saved outputs in notebooks/02_finetuning.ipynb, cells running sweep_lr_a/b/c and sweep_epochs. The first table compares learning rates at 20 configured epochs. The second compares configured epoch counts at 9e-5. Runs rank by overall validation accuracy, then positive accuracy, then lower validation loss. Within each run, the trainer selects the checkpoint by validation loss. The winning run exported sweep_runs/lr9e-05_ep20/checkpoint-255 to bart-selected-20261201T030635Z. Both December 1 comparison archives independently reload this export and report 28/40 overall, 20/32 positives, 8/8 negatives, zero invalid outputs and loss 0.14101. Sweep tables retain the original sweep scorer; the selected model's 70% result also holds under the corrected comparison parser. Re-scoring every sweep candidate remains necessary to establish whether parser changes affect the full ranking.
