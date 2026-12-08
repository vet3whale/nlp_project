## The extraction task

> Supply voltage must be between 1.8 V and 5.5 V at 25 °C.

| Parameter | Operator | Value | Unit | Condition |
|---|---|---:|---|---|
| Supply voltage | ≥ | 1.8 | V | at 25 °C |
| Supply voltage | ≤ | 5.5 | V | at 25 °C |

A range produces <strong class="goal-highlight">two rows</strong>. No requirement produces only the header.

<p class="small">JSON stores annotations. The model generates TSV.</p>

<!-- notes -->
Illustrative example. Sources: report/final_report.docx, section 2; notebooks/05_final_evaluation.ipynb, serialize_requirements. Actual TSV operators are ASCII >= and <=. Null conditions become an empty fifth field.
