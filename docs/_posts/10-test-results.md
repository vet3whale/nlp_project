## DPO reaches 84.4% on test

| Method | Correct / 45 | Accuracy | Invalid |
|---|---:|---:|---:|
| Rules | 28 | 62.2% | 0 |
| Untuned BART | 0 | 0.0% | 45 |
| SFT BART | 35 | 77.8% | 4 |
| **SFT + DPO** | **38** | **84.4%** | **2** |
| API model | 9 | 20.0% | 31 |

<p class="goal-statement">DPO adds <strong class="goal-highlight">6.7 percentage points</strong> over SFT.</p>

<p class="small">API errors include 31 invalid TSV outputs. Simple formatting cleanup did not improve its score.</p>

<!-- notes -->
Sources: report/final_report.docx, section 6.3; saved test and formatting results in notebooks/05_final_evaluation.ipynb and 06_analysis.ipynb. Test contains 45 selected passages from three held-out families. API model configured as gpt-6-luna. API and BART instructions and output limits differ; this result does not establish stronger general extraction ability than the API model. SFT and DPO each get all nine negatives correct.
