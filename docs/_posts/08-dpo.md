## DPO learns from output preferences

For the same passage, prefer the gold TSV over a wrong answer.

| Example | Operator |
|---|---|
| Preferred: voltage is at most 3.6 V | ≤ |
| Rejected: reversed bound | ≥ |

- Frozen reference: the selected SFT model.
- 135 pairs: 5 sampled SFT errors, 130 constructed errors.
- Epoch 2 selected: 31/40 validation, zero invalid outputs.

<p class="goal-statement">Validation improves from <strong class="goal-highlight">70.0% to 77.5%</strong>.</p>

<!-- notes -->
Sources: report/final_report.docx, sections 3.4 and 6.2; notebooks/04_dpo_training.ipynb. Example is illustrative. Constructed rejected outputs change operators or add false requirements to negatives. All pairs come from training passages. DPO compares chosen/rejected log-probability differences relative to a frozen SFT reference; beta=0.1. Epoch 1: 30/40. Epoch 2: 31/40 without invalid outputs. Epoch 3: 31/40 with one invalid output. Preference data is mainly synthetic.
