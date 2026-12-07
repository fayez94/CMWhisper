# CMWhisper: Engineering and Research Journey

## 1. Project Overview

CMWhisper is a research-oriented automatic speech recognition
system for code-mixed Bangla-English speech.

The project originated as undergraduate research at CUET in
2024 and was revisited in 2026 to recover research artifacts,
evaluate historical checkpoints, optimize dataset storage,
develop a web application, and establish a maintainable
software engineering architecture.

## 2. Research Problem Identification

Challenge:
Conventional speech recognition systems struggle with speech
containing both Bangla and English within the same sentence.

Approach:
Investigated multilingual speech recognition and adapted
pretrained Whisper models for Bangla-English code-mixed speech.

## 3. Dataset Development

Challenge:
Limited availability of dedicated Bangla-English code-mixed
speech recognition datasets.

Solution:
- Collected code-mixed textual samples.
- Recorded corresponding speech samples.
- Prepared audio-transcription pairs.
- Organized training, validation, and evaluation data.

The original manuscript reported 1,700 samples, including
100 evaluation samples. The recovered hosted dataset
contains 1,600 samples.

The original dataset was recorded using a single speaker,
which limits speaker-level generalization.

## 4. Audio Preprocessing and Feature Extraction

Challenge:
Audio inputs required consistent formatting before training
and inference.

Solution:
- Converted audio to mono for model processing.
- Resampled audio to 16 kHz.
- Prepared log-Mel spectrogram features.
- Applied Whisper tokenization.
- Prepared inputs using padding and truncation.

## 5. Original Model Fine-Tuning

Fine-tuned pretrained Whisper models for Bangla-English
code-mixed automatic speech recognition during the original
2024 research.

The research investigated model performance using Word Error
Rate (WER) and Character Error Rate (CER).

## 6. Historical Research Recovery

Challenge:
Research artifacts were distributed across historical
notebooks, cloud storage, model repositories, and training logs.

Solution:
- Recovered original research notebooks.
- Recovered evaluation audio and reference transcriptions.
- Inspected historical model revisions.
- Recovered training configuration files.
- Recovered TensorBoard evaluation records.

The recovered historical training parameters are available in:

[Training configuration](../configs/original_medium_training_parameters_2024.csv)

## 7. Historical Checkpoint Recovery

Recovered and evaluated three model variants:

- Whisper Small
- Whisper Medium, step 7500
- Whisper Medium, step 4000

Historical training records contained 15 evaluation points.

The minimum recorded historical WER was approximately 34.25%,
first observed at step 4000.

Historical and current evaluation protocols may differ.

## 8. Hugging Face Dataset Viewer Failure

Challenge:
The original hosted dataset produced a TooBigContentError
during dataset viewer processing.

Investigation:
- Inspected Parquet file sizes.
- Examined row-group metadata.
- Identified oversized row groups.
- Investigated page-level indexing.

The original dataset contained 11 Parquet files and
1,600 samples, occupying approximately 5 GB.

## 9. Parquet Row-Group Optimization

Solution:
Reorganized the Parquet dataset into smaller row groups
without changing the underlying audio or transcription data.

Optimization stages:

| Stage | Row groups |
|---|---:|
| Original dataset | 22 |
| First optimization | 165 |
| Page-index optimization | 324 |

The first optimization improved storage organization.
The second introduced smaller row groups and page indexes.

Audio playback improved, but Data Studio processing still
required further optimization.

## 10. Lossless Audio Compression

Challenge:
Large embedded WAV audio files increased dataset storage
and processing requirements.

Solution:
Converted PCM WAV audio into lossless FLAC format.

Validation:
- Compared decoded PCM samples.
- Verified sample-rate preservation.
- Verified transcription preservation.
- Preserved all 1,600 hosted samples.
- Validated remote dataset accessibility.

Results:
- Approximately 67% storage reduction.
- Optimized dataset size of approximately 1.55 GiB.
- Maximum row-group size reduced to approximately 8 MiB.
- Dataset Viewer, audio playback, and Data Studio validated.

No lossy audio compression was introduced.

## 11. Dataset and Model Documentation

Prepared documentation describing:

- Research objectives.
- Dataset composition.
- Audio preprocessing.
- Model evaluation.
- Dataset optimization.
- Research limitations.
- Responsible use.

Final reconciliation of model metadata and exact checkpoint
revisions remains necessary.

## 12. Web Application Development

Developed a Gradio-based research application supporting:

- Audio file uploads.
- Microphone recording.
- Bangla-English transcription.
- Text download.
- Research overview.
- Dataset information.
- Model information.
- Performance evaluation.
- Engineering documentation.

The application uses Python, PyTorch, Transformers,
Librosa, and Gradio.

## 13. Cloud Deployment

Challenge:
Running Whisper inference in a hosted environment required
appropriate dependency and GPU management.

Solution:
- Configured Hugging Face Spaces.
- Configured the application dependencies.
- Integrated ZeroGPU execution.
- Used GPU-decorated inference functions.
- Validated hosted transcription functionality.

The research application remains private.

[Research application](https://huggingface.co/spaces/fayez94/Bangla-English-ASR)

## 14. Browser Compatibility and Debugging

Challenge:
The private hosted application encountered browser access
issues associated with Safari privacy restrictions.

Solution:
Investigated cross-site tracking restrictions and tested
alternative browser configurations.

Application access was restored using a compatible
browser configuration.

## 15. Comparative Model Evaluation

Recovered 100 evaluation samples and evaluated three
historical model variants.

Evaluation included:

- Raw WER and CER.
- Normalized WER and CER.
- Inference duration.
- Checkpoint comparison.
- Relative error reduction.

No additional model training was performed during the
2026 comparative evaluation.

## 16. Text Normalization

Challenge:
Formatting, punctuation, Unicode representation, and
other textual differences affected evaluation scores.

Solution:
Investigated raw scoring and two normalization protocols.

| Model | Raw WER | Normalized WER | Normalized CER |
|---|---:|---:|---:|
| Whisper Small | 43.19% | 24.77% | 11.31% |
| Medium 7500 | 43.12% | 25.62% | 10.53% |
| Medium 4000 | 44.20% | 26.26% | 10.73% |

Whisper Small achieved approximately 42.65% relative WER
reduction under the final normalization protocol.

These improvements reflect changes in evaluation scoring,
not additional training or model-weight improvements.

## 17. Error Analysis

Investigated recognition errors through:

- Word substitutions.
- Word deletions.
- Word insertions.
- Language-specific errors.
- Mixed-script errors.
- Punctuation differences.
- Sample-level WER distributions.

Detailed evaluation artifacts were retained in the
research archive.

## 18. Inference Efficiency and Model Selection

| Model | Average recorded inference time |
|---|---:|
| Whisper Small | 2.38 seconds |
| Medium 7500 | 4.55 seconds |
| Medium 4000 | 4.56 seconds |

Whisper Small achieved the lowest normalized WER and
lowest recorded inference time.

Medium 7500 achieved the lowest normalized CER.

Whisper Small was provisionally recommended for deployment
based on its observed accuracy-efficiency trade-off.

Controlled hardware benchmarking remains pending.

## 19. Research Backup and Reproducibility

Preserved research artifacts including:

- Evaluation CSV files.
- Performance comparison figures.
- Historical training parameters.
- Environment information.
- Dependency snapshots.
- Model selection summaries.

Created a research archive and performed archive integrity
checks.

Complete independent numerical reproduction remains pending.

## 20. Research Paper Modernization

Revised the unpublished research manuscript to incorporate:

- Recovered research artifacts.
- Updated dataset documentation.
- Historical checkpoint comparisons.
- Normalization experiments.
- Error analysis.
- Inference efficiency.
- Web application architecture.
- Research limitations.

Final manuscript review and scientific verification
remain necessary.

## 21. Modular Software Engineering Architecture

Challenge:
Research notebooks alone were insufficient for maintaining
a structured and reusable software project.

Solution:
Established a modular Python package containing:

- Configuration management.
- Audio preprocessing.
- Model inference.
- Text normalization.
- Evaluation metrics.

Separated application code, evaluation scripts, tests,
research results, figures, and documentation.

## 22. Dependency and Environment Management

Established:

- Python virtual environment.
- pyproject.toml package configuration.
- Dependency requirements.
- Dependency lock snapshot.
- Environment variable template.
- Git ignore rules for local environments and secrets.

Python 3.13 was used for local software testing.

## 23. Automated Testing and Code Quality

Implemented tests covering:

- Word Error Rate.
- Character Error Rate.
- Code-mixed text.
- Unicode normalization.
- Whitespace normalization.
- Audio preprocessing.
- Missing audio handling.
- Package metadata.
- Normalized evaluation integration.

Recorded local verification:

- 14 automated tests passed.
- Overall measured code coverage: 60%.
- Inference module coverage: 0%.

The inference coverage gap remains a future testing task.

## 24. Continuous Integration

Configured GitHub Actions for automated quality checks.

The workflow includes dependency validation, linting,
formatting verification, and automated testing.

Used feature branches and pull requests to integrate changes
into the main branch after successful CI checks.

## 25. macOS Inference Device Stabilization

Challenge:
Inference encountered stability problems involving Apple
Silicon device selection.

Solution:
Investigated the MPS execution path and introduced a CPU
fallback for stable macOS inference.

The fix was integrated through pull request #6.

Automated CI checks passed following integration.

## 26. Research Artifact Integration

Integrated selected research artifacts into the Git repository:

- Experimental summaries.
- Checkpoint comparisons.
- Normalization ablation results.
- Model efficiency comparisons.
- Historical training configuration.
- Research figures.
- Environment documentation.

The integration was completed through pull request #7.

## 27. Research Documentation Integration

Created dedicated documentation for experimental results
and research reproducibility.

- [Experiments](EXPERIMENTS.md)
- [Reproducibility](REPRODUCIBILITY.md)

Documentation links were checked before integration.

The documentation was merged through pull request #8.

## 28. Repository Documentation

Enhanced the project README with:

- Research objectives.
- Key features.
- Performance results.
- Research visualizations.
- Installation instructions.
- Application execution instructions.
- Testing instructions.
- Research resources.
- Research team information.
- Research limitations.

Also established citation metadata and a project changelog.

## 29. Research Resources

- [GitHub repository](https://github.com/fayez94/CMWhisper)
- [Hugging Face model](https://huggingface.co/fayez94/whisper-medium_codeMixed_ASR)
- [Hugging Face dataset](https://huggingface.co/datasets/fayez94/code-mixed-bangla-english-asr)
- [Research application](https://huggingface.co/spaces/fayez94/Bangla-English-ASR)

## 30. Remaining Research and Engineering Tasks

- Verify exact model checkpoint revisions.
- Confirm evaluation dataset independence.
- Reconcile historical and current evaluation protocols.
- Verify exact normalization implementations.
- Perform controlled hardware benchmarks.
- Improve inference test coverage.
- Validate performance on unseen speakers.
- Finalize manuscript and citation metadata.
- Verify deployment checkpoint consistency.

CMWhisper remains an active research and software
engineering project rather than a fully validated
production-grade speech recognition system.
