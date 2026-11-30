## Hyperparameter sweep

Seven learning rates were screened at 20 epochs, then four epoch counts were tested at the winning rate.

| Learning rate | 3e-5 | 4e-5 | 5e-5 | 6e-5 | 7e-5 | 8e-5 | 9e-5 |
|---|---:|---:|---:|---:|---:|---:|---:|
| Validation accuracy | 35.0% | 45.0% | 35.0% | 45.0% | **52.5%** | 30.0% | 32.5% |

Fixed at **7e-5 LR**:

| Training epochs | 10 | 15 | 20 | 25 |
|---|---:|---:|---:|---:|
| Validation accuracy | **55.0%** | 32.5% | 52.5% | 52.5% |

<p>Best Config was <span class="goal-highlight">LR of <strong class="goal-highlight">7e-5</strong> and <strong class="goal-highlight">10</strong> training epochs</span>, with 55.0% validation accuracy.</p>

<!-- notes -->
Source: saved outputs in Section 11 of notebooks/02_finetuning.ipynb. The first table compares learning rates at 20 epochs. The second compares epoch counts at 7e-5. The notebook ranks runs by overall validation accuracy, then positive accuracy, then lower validation loss. The winning configuration scored 22/40 and exported sweep_runs/lr7e-05_ep10/checkpoint-170.
