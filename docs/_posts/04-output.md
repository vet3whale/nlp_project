## What the model extracts

Illustrative passage:

> Supply voltage must be between 1.8 V and 5.5 V at 25 °C.

| Parameter | Operator | Value | Unit | Condition |
|---|---|---:|---|---|
| Supply voltage | >= | 1.8 | V | at 25 °C |
| Supply voltage | <= | 5.5 | V | at 25 °C |

The model generates a TSV table with these five columns. A range requires **two requirements**.

A passage without a target constraint should produce only the TSV header.

<!-- notes -->
Illustrative example, not a measurement from a particular device. Dataset records remain JSON. The latest BART training and evaluation serialize requirements as tab-separated rows with the exact header parameter/operator/value/unit/condition. A null condition becomes an empty final field. Source: notebooks/02_finetuning.ipynb and notebooks/03_bart_comparison.ipynb.
