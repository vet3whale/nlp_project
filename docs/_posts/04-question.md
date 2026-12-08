## Research question

<p class="goal-statement">From a <strong class="goal-highlight">generalist model</strong> to a <strong class="goal-highlight">task-specific specialist</strong>.</p>

> Can fine-tuning turn BART-base into a specialist for extracting numerical limits and their conditions?

- **SFT is the main fine-tuning stage:** learn from passages and gold outputs.
- **Inspired by ADELIE (Qi et al., 2024):** explore whether adding DPO improves the SFT model.

<p class="small">Compare <strong class="goal-highlight">SFT</strong> with <strong class="goal-highlight">SFT + DPO</strong>.</p>

<!-- notes -->
Sources: report/final_report.docx, sections 1 and 3; notebooks/02_finetuning.ipynb and 04_dpo_training.ipynb. Generalist refers to BART-base's broad pretraining, not an instruction-following chat model. SFT is the main adaptation stage. ADELIE (Qi et al., 2024) motivates exploring the additional preference-training stage for information extraction. This project adapts that idea to BART and a narrow datasheet schema; it is not a reproduction of ADELIE. The experiment compares SFT with the complete added DPO stage, without a continued-SFT control.
