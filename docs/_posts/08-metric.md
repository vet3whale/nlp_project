## Model evaluation

A passage is correct only when the **complete predicted requirements list** matches the annotation after normalization.

- Preserve parameter, operator, value, unit, and condition.
- Ignore requirement order and supported formatting differences.
- Count missing bounds, extra requirements, and invalid TSV as incorrect.
- Report positive and negative accuracy separately.

**Accuracy = correctly extracted passages / total passages**

<p class="small">Validation loss tracks token prediction. It is not the same as extraction accuracy.</p>

<!-- notes -->
Sources: parse_requirements and scoring in notebooks/03_bart_comparison.ipynb and notebooks/03a_bart_comparison_oneshot_prompt.ipynb. The comparison parser requires the exact TSV header, five fields per row and finite numeric values. It preserves an empty final condition field. Normalization strips surrounding field whitespace, lowercases parameter/condition text, normalizes micro-unit symbols, casts numeric values, and sorts requirements while preserving duplicates and unit case. It does not implement general unit conversion. Invalid output counts as incorrect, including on negative passages. Notebook 02's sweep parser differs: it strips the entire output and accepts a header prefix. Latest exported validation predictions were independently re-scored with the comparison parser.
