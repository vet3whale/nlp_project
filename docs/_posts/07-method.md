## BART fine-tuning

**Supervised training:** labeled passages and their expected JSON outputs were provided to BART-base to fine-tune it for requirement extraction.

**Input:** extraction instruction plus a datasheet passage.

**Target:** annotated requirements serialized as JSON.

- Switched from FLAN-T5-small after tokenizer checks found limitations for target symbols.
- Fine-tuned BART on 135 examples using cross-entropy loss.
- Selected checkpoints by validation loss and compared runs by positive accuracy and loss.

<!-- notes -->
Source: notebooks/02_finetuning.ipynb. BART-base passed the recorded target tokenization round-trip checks. The training pairs provide supervision for the passage-to-requirements task. Current selected model: checkpoint-255, chosen by the user for the remaining comparisons.
