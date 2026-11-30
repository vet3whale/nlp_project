## Errors and limitations

- **Tokenizer limitations:** Switched from FLAN-T5-small after tokenizer checks found limitations for target symbols.
- **Training reproducibility:** Enabled deterministic cuDNN settings, disabled cuDNN benchmarking, and fixed random seeds to improve consistency across repeated runs.

<!-- notes -->
Source: notebooks/02_finetuning.ipynb. Runtime setup uses set_seed(SEED, deterministic=True), torch.backends.cudnn.deterministic = True, and torch.backends.cudnn.benchmark = False. run_config also resets the seed with deterministic=True and passes seed/data_seed to training arguments. The notebook includes a repeated-run accuracy check. These settings address reproducibility, but matching aggregate accuracy alone does not prove identical weights or predictions, and the code does not establish reproducibility across different hardware or software environments.
