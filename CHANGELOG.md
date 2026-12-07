# Changelog

All notable changes to CMWhisper will be documented in this file.

## [Unreleased]

## [0.2.0] - Research and Engineering Release

### Research and Engineering Milestones

- Recovered historical model checkpoints and training records.
- Optimized dataset storage using lossless FLAC compression.
- Evaluated three Whisper checkpoints on 100 recovered samples.
- Compared raw and normalized WER and CER.
- Integrated experimental results and research visualizations.
- Developed a modular Python package and Gradio application.
- Documented cloud deployment and engineering challenges.
- Added reproducibility and experimental documentation.
- Enhanced README with research results and engineering history.

### Known Limitations

- Independent test-set validation remains pending.
- Controlled hardware benchmarking remains pending.
- Exact deployment checkpoint requires verification.
- Complete numerical reproducibility remains pending.


### Added
- Modular Python package architecture.
- Configurable Whisper inference engine.
- CUDA, Apple MPS, and CPU device selection.
- Audio preprocessing and resampling.
- Basic text normalization.
- WER and CER evaluation metrics.
- Gradio web application.
- Automated unit and integration tests.
- GitHub Actions CI pipeline.
- Dependency management and environment configuration.
- Research documentation and citation metadata.

### Improved
- Code organization and maintainability.
- Dependency reproducibility.
- Automated linting and formatting.
- Cross-platform installation validation.

### Verified
- 14 automated tests passed locally.
- Ruff linting and formatting checks passed.
- Clean virtual environment installation passed.
- GitHub Actions CI workflow passed.

## [0.1.0] - Initial development

- Initialized the CMWhisper research repository.
- Established the project directory structure.
- Configured Python package metadata.
