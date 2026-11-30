## Evaluation on unseen families

| Split | Families | Positive | Negative | Total |
|---|---:|---:|---:|---:|
| Training | 7 | 109 | 26 | 135 |
| Validation | 2 | 32 | 8 | 40 |
| Test | 3 | 36 | 9 | 45 |

Device families stay in one split. The seeded split preserves the original pilot assignments.

**Validation:** MCP9808 and MPL3115A2

**Test:** BME280, FDC1004, and SHT31

<p class="small">Validation compares training settings and model candidates; the test set compares all four methods after their settings are fixed.</p>

<!-- notes -->
Sources: notebooks/01_data_extraction.ipynb and notebooks/02_finetuning.ipynb. GroupShuffleSplit uses seed 42 for new family assignments. The notebook has loaded/tokenized test data, but no final test predictions were found. Test data must not guide model selection.
