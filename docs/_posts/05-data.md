## 220 passages from 12 datasheets

PyMuPDF extraction, passage selection, and annotation.

| Split | Families | Positive | Negative | Total |
|---|---:|---:|---:|---:|
| Training | 7 | 109 | 26 | 135 |
| Validation | 2 | 32 | 8 | 40 |
| Test | 3 | 36 | 9 | 45 |

**Each device family stays in one split.**

<p class="small">Include operating and stress bounds with their context. Exclude typical-only values and ESD qualification ratings.</p>

<p class="small">Test families: BME280, FDC1004, SHT31.</p>

<!-- notes -->
Sources: report/final_report.docx, section 2; data/splits; data/annotation_notes.md; README.md. Totals: 177 positive and 43 negative passages. The original 100 examples were user-reviewed; additional annotations and later corrections still require confirmation. Evaluation starts with selected passages, not raw PDF files.
