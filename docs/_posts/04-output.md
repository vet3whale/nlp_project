## What the model extracts

Illustrative passage:

> Supply voltage must be between 1.8 V and 5.5 V at 25 °C.

| Parameter | Operator | Value | Unit | Condition |
|---|---|---:|---|---|
| Supply voltage | >= | 1.8 | V | at 25 °C |
| Supply voltage | <= | 5.5 | V | at 25 °C |

The model generates a JSON list with these five fields. A range requires **two requirements**.

A passage without a target constraint should produce `[]`.

<!-- notes -->
Illustrative example, not a measurement from a particular device. Schema: passage plus requirements; each requirement has parameter, operator, value, unit, condition. A condition is null if none is stated.
