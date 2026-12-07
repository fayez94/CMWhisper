# Research Experiments

## 1. Research Objective

Evaluate Bangla-English code-mixed speech recognition
using recovered Whisper checkpoints and investigate
the impact of text normalization.

## 2. Historical Training (2024)

The original research involved fine-tuning Whisper
for Bangla-English code-mixed speech recognition.

Recovered training parameters:

- Learning rate: 1e-5
- Training batch size: 12
- Evaluation batch size: 4
- Warmup steps: 500
- Optimizer: AdamW
- Random seed: 42
- Evaluation interval: 500 steps

The lowest recorded historical validation WER
was approximately 34.25%, first observed at step 4000.

## 3. Comparative Evaluation (2026)

Three checkpoints were evaluated using 100
recovered test samples.

| Model | Raw WER | Raw CER | V2 WER | V2 CER |
|---|---:|---:|---:|---:|
| Whisper Small | 43.19% | 17.11% | 24.77% | 11.31% |
| Medium Step 4000 | 44.20% | 16.66% | 26.26% | 10.73% |
| Medium Step 7500 | 43.12% | 16.31% | 25.62% | 10.53% |

## 4. Normalization Ablation

Three scoring protocols were investigated:

- Raw evaluation
- Normalization V1
- Normalization V2

| Model | Relative WER Reduction |
|---|---:|
| Whisper Small | 42.65% |
| Medium Step 4000 | 40.59% |
| Medium Step 7500 | 40.58% |

These reductions reflect changes in text normalization
and scoring, not additional model training.

## 5. Inference Efficiency

| Model | Average Recorded Inference Time |
|---|---:|
| Whisper Small | 2.38 seconds |
| Medium Step 4000 | 4.56 seconds |
| Medium Step 7500 | 4.55 seconds |

Hardware consistency requires further verification.

## 6. Model Selection

- Lowest normalized WER: Whisper Small (24.77%).
- Lowest normalized CER: Medium Step 7500 (10.53%).
- Lowest recorded latency: Whisper Small (2.38 seconds).

Whisper Small is the provisional deployment candidate
based on the observed WER and latency trade-off.

## 7. Experimental Artifacts

- [Experimental Summary](../results/final_experimental_summary.csv)
- [Checkpoint Comparison](../results/comprehensive_checkpoint_comparison.csv)
- [Error Reduction](../results/comprehensive_error_reduction.csv)
- [Inference Efficiency](../results/model_efficiency_comparison.csv)
- [Model Selection](../results/final_model_selection.csv)
- [Training Parameters](../configs/original_medium_training_parameters_2024.csv)

## 8. Performance Figures

### WER Comparison

![WER Comparison](../figures/comprehensive_wer_comparison.png)

### CER Comparison

![CER Comparison](../figures/comprehensive_cer_comparison.png)

### Historical Training Progress

![Historical WER](../figures/original_medium_wer_history_2024.png)

## 9. Experimental Limitations

- Limited dataset size and speaker diversity.
- Independent test-set validation remains pending.
- Historical and current scoring protocols may differ.
- Controlled hardware benchmarking remains pending.
- Generalization to unseen speakers requires further evaluation.

The results represent research findings rather than
production-level performance guarantees.
