## Errors and limitations

- **Missing bounds:** some initial predictions returned only the minimum of a MIN/MAX pair.
- **False requirements:** typical values and ESD ratings can trigger hallucinations.
- **Invalid JSON:** malformed outputs fail extraction even when parts look plausible.


<!-- notes -->
Sources: notebook mismatch outputs, report/report.docx, and rerun metrics. These are observed error categories from initial inspection, not an exhaustive error breakdown of the rerun. Rerun predictions have not yet been supplied. The no-repeat-ngram restriction in the initial evaluation may have contributed to missing requirements; the sweep explicitly disables it.
