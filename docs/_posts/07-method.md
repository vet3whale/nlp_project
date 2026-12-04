## BART fine-tuning

**Supervised training:** labeled passages and their expected TSV outputs teach BART-base to extract requirements.

**Input:** extraction instruction plus a datasheet passage.

**Target:** annotated requirements serialized as a five-column TSV table.

- Fine-tuned BART on 135 examples using cross-entropy loss.
- Selected checkpoints within runs by validation loss.
- Ranked runs by overall validation accuracy, then positive accuracy and lower loss.

<!-- notes -->
Sources: notebooks/02_finetuning.ipynb and results/bart_validation_20261201T223134Z_a75b92/run_manifest.json. Selected export: bart-selected-20261201T030635Z. Selected checkpoint: sweep_runs/lr9e-05_ep20/checkpoint-255. Configured training duration: 20 epochs at learning rate 9e-5, seed 42, input cap 512 and target cap 384. The checkpoint name records the selected saved step, rather than the configured final training epoch. Evaluation uses eight beams, no sampling, and max_new_tokens=384.
