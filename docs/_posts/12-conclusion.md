## Conclusion

Fine-tuned BART correctly extracted **28 of 40 validation passages (70%)**, with valid TSV output on all 40.

Untuned BART scored **0/40**, with or without one labeled example in its prompt.

**Next:** complete rules and API baselines, finalize scoring, then evaluate all four methods on the 45 held-out passages.

In the longer term, I hope this framework could support documentation assistance within embedded-systems IDEs, helping programmers interpret hardware requirements as they write low-level code.

<!-- notes -->
Result sources: results/bart_validation_20261201T223134Z_a75b92/comparison.csv and results/bart_oneshot_validation_20261201T223616Z_ae1004/comparison.csv. Validation evidence supports the improvement for this checkpoint and these untuned prompts. Held-out test performance and the gap to an API model remain unknown. Before test evaluation, reconcile sweep/parser differences, finalize unit normalization, confirm outstanding annotation corrections, and freeze prompts, checkpoint and diagnostic answers. Source for the future application: report/report.pdf, Problem Overview, page 1. IDE support remains a future application.
