## Every requirement must match

A passage is correct only when the complete output matches the annotation.

- Keep every bound, operator, unit, and condition.
- Normalize numbers, supported units, and text case.
- Ignore row order, but keep duplicate rows.
- Count missing rows and malformed TSV as wrong.

<p class="goal-statement">Dropping <strong class="goal-highlight">“at 25 °C”</strong> makes an otherwise correct bound fail.</p>

<p class="small">Report overall, positive, and negative accuracy separately.</p>

<!-- notes -->
Sources: report/final_report.docx, section 5.1; notebooks/05_final_evaluation.ipynb, parse_requirements and score_output. Parameters and conditions are lowercased; unit case remains meaningful. The declared scales cover V, A, s, Hz, and Pa and listed multiples. Exact-match compares full multisets of parsed rows. Request failures remain in denominators; zero occurred in the saved evaluation. Validation supports selection; it is not an untouched final test.
