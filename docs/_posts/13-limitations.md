## Limits of the evidence

- Only 45 test passages from three device families.
- Annotation corrections still need confirmation.
- Most DPO rejected answers are constructed errors.
- No continued-SFT control to isolate the DPO objective.
- Manual error review is incomplete: 0/115 rows reviewed.
- API and BART use different prompts and output limits.

<p class="goal-statement">Robustness to <strong class="goal-highlight">controlled wording changes</strong> is outside the final evaluation.</p>

<!-- notes -->
Sources: report/final_report.docx; data/annotation_notes.md; notebooks/04_dpo_training.ipynb and 06_analysis.ipynb. The 115 rows are incorrect method/passage combinations across all five methods, not 115 unique test passages. Without a continued-SFT control the comparison measures the complete added preference-training stage. The report marks results analysis complete, but the saved manual worksheet is unreviewed.
