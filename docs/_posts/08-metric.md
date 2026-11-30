## Extraction accuracy

A passage is correct only when the **complete predicted requirements list** matches the annotation after normalization.

- Preserve parameter, operator, value, unit, and condition.
- Ignore requirement order and supported formatting differences.
- Count missing bounds, extra requirements, and invalid JSON as incorrect.
- Report positive and negative accuracy separately.

**Accuracy = correctly extracted passages / total passages**

<p class="small">Validation loss tracks token prediction. It is not the same as extraction accuracy.</p>

<!-- notes -->
Source: parse_requirements and score_predictions in notebooks/02_finetuning.ipynb. Sweep normalization strips whitespace, lowercases parameter/condition text, normalizes micro-unit symbols, casts numeric values, and sorts requirements. It does not implement general unit conversion. The older evaluation cell incorrectly maps malformed outputs to an empty list and must not be used for final scoring.
