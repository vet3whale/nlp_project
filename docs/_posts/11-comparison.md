## Project milestones

| Milestone | Status |
|---|---|
| 1. Problem definition and literature review | Completed |
| 2. Data collection and extraction | Completed |
| 3. Dataset construction | Completed |
| 4. Dataset splitting | Completed |
| 5. Model preparation and initial fine-tuning | Completed |
| 6. Preliminary evaluation and learning-rate sweep | Completed |
| 7. Further tuning and model selection | Selected, scorer audit pending |
| 8. Baseline comparisons | BART complete, rules/API pending |
| 9. Final evaluation and analysis | Planned |
| 10. Final reporting and reproducibility | In progress |

<!-- notes -->
Milestones follow section 8 of report/report.pdf (pages 4–5). The December 1 archives verify completed validation runs for notebooks 03 and 03a on bart-selected-20261201T030635Z, checkpoint-255 from lr9e-05_ep20, with 70% fine-tuned accuracy. Baseline completion applies only to untuned BART zero-shot and the supplemental one-shot experiment. Rules and an identified API model still need validation under the common scorer. Before freezing selection, reconcile the sweep and comparison parsers and finalize normalization. Then freeze checkpoint, data, prompts and diagnostics before evaluating all four primary methods on the 45 held-out passages. Annotation notes record corrections that still need final confirmation. Final reporting must preserve those qualifications.
