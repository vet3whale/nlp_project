## About the model

**BART-base (`facebook/bart-base`)** is a pretrained Transformer neural network for sequence-to-sequence tasks.

- **Encoder:** reads the passage using context from both directions.
- **Decoder:** generates the JSON requirements list one token at a time, using the encoded passage and previous output tokens.
- **Architecture:** 6 encoder layers and 6 decoder layers, with approximately 139 million parameters.

<p class="goal-statement"><strong>Fine-tune a <span class="goal-highlight">compact general-purpose model</span> into a <span class="goal-highlight">task-specific specialist</span>.</strong></p>

<!-- notes -->
Architecture sources: https://huggingface.co/facebook/bart-base and https://huggingface.co/docs/transformers/model_doc/bart . Local verification: results/selected_bart_2026-11-30/config.json records 6 encoder layers, 6 decoder layers, 12 attention heads per layer, and hidden size 768. notebooks/02_finetuning.ipynb records 139,420,416 parameters. The encoder is bidirectional and the decoder is autoregressive. The task generates structured text rather than assigning a single classification label.
