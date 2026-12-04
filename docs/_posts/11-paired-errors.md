## Three test errors corrected

| SFT and DPO outcome | Passages |
|---|---:|
| Both correct | 35 |
| Corrected by DPO | 3 |
| Regression after DPO | 0 |
| Both wrong | 7 |

**Corrected example:** both temperature bounds retain their condition.

**Remaining error:** a supply-ripple condition becomes a broken extra line.

<p class="goal-statement">All three gains come from <strong class="goal-highlight">positive passages</strong>.</p>

<!-- notes -->
Source: notebooks/06_analysis.ipynb, saved paired_counts and show_case outputs. Corrected case: test-006-f0f7c433d7, operating temperature bounds -40 and 85 °C with condition “Pressure sensor operational range; full supply-voltage range”. Remaining case: test-000-dd5696006f, supply ripple ≤ 50 mVpp should qualify VDD bounds; DPO emits malformed multiline TSV. SFT positive exact match 26/36; DPO 29/36. These inspected cases are not a completed human error taxonomy. Zero observed regressions does not establish statistical significance.
