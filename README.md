# CMWhisper

[![CMWhisper CI](https://github.com/fayez94/CMWhisper/actions/workflows/ci.yml/badge.svg?branch=main)](https://github.com/fayez94/CMWhisper/actions/workflows/ci.yml)


**Automatic Speech Recognition for Code-Mixed Bangla-English Language**

CMWhisper is a research-oriented automatic speech recognition (ASR) system designed to transcribe speech containing both Bangla and English using fine-tuned Whisper models.

Originally developed in 2024 at Chittagong University of Engineering & Technology (CUET), the project was revisited in 2026 to improve reproducibility, evaluate historical model checkpoints, optimize dataset storage, and establish a modular software engineering architecture.

## Key Features

- Bangla-English code-mixed speech recognition
- Modular Python package
- Audio preprocessing and resampling
- Whisper-based inference engine
- Unicode-aware text normalization
- Word Error Rate (WER) and Character Error Rate (CER)
- Gradio web application
- CUDA, Apple MPS, and CPU device selection
- Automated testing and GitHub Actions CI

## Research Results

| Model | Raw WER | Normalized WER | Normalized CER | Avg. inference |
|---|---:|---:|---:|---:|
| Whisper Small | 43.19% | 24.77% | 11.31% | 2.38 s |
| Whisper Medium (7500) | 43.12% | 25.62% | 10.53% | 4.55 s |
| Whisper Medium (4000) | 44.20% | 26.26% | 10.73% | 4.56 s |

The 2026 evaluation used 100 recovered evaluation samples. Normalized results were obtained through text normalization without additional model training.

The reported inference times are observational measurements rather than controlled hardware benchmarks.

## Research Visualizations

### Word Error Rate (WER)

![WER Comparison](figures/comprehensive_wer_comparison.png)

### Character Error Rate (CER)

![CER Comparison](figures/comprehensive_cer_comparison.png)

### Historical Training Progress

![Historical WER](figures/original_medium_wer_history_2024.png)

## Research Documentation

- [Reproducibility Guide](docs/REPRODUCIBILITY.md)
- [Experimental Documentation](docs/EXPERIMENTS.md)
- [Final Experimental Summary](results/final_experimental_summary.csv)
- [Checkpoint Comparison](results/comprehensive_checkpoint_comparison.csv)
- [Model Selection](results/final_model_selection.csv)
- [Training Configuration](configs/original_medium_training_parameters_2024.csv)

## Engineering Journey

CMWhisper evolved from undergraduate research in 2024 into
a structured research and software engineering project in 2026.

Major milestones include:

- Original dataset development and Whisper fine-tuning.
- Historical research and model checkpoint recovery.
- Hugging Face dataset viewer troubleshooting.
- Lossless dataset optimization with approximately 67% storage reduction.
- Gradio application development and ZeroGPU deployment.
- Comparative evaluation of three model checkpoints.
- Text normalization and detailed error analysis.
- Modular Python package development.
- Automated testing and GitHub Actions CI.
- Research documentation and reproducibility improvements.

[Read the Complete Engineering Journey](docs/ENGINEERING_JOURNEY.md)

## Project Structure

```text
CMWhisper/
├── .github/
│   └── workflows/
├── app/
├── configs/
├── docs/
├── figures/
├── results/
├── evaluation/
├── scripts/
├── src/
│   └── cmwhisper/
│       ├── __init__.py
│       ├── config.py
│       ├── inference.py
│       ├── metrics.py
│       ├── normalization.py
│       └── preprocessing.py
├── tests/
├── pyproject.toml
├── requirements.txt
├── requirements-lock.txt
├── CHANGELOG.md
├── CITATION.cff
└── README.md
```

## Installation

```bash
git clone https://github.com/fayez94/CMWhisper.git
cd CMWhisper

python3 -m venv .venv
source .venv/bin/activate

python -m pip install --upgrade pip
python -m pip install -e ".[app,dev]"
```

Python 3.13 has been tested locally and through GitHub Actions. Access to the private repository is required.

## Run the Application

```bash
python app/app.py
```

## Testing and Code Quality

```bash
python -m pip check
ruff check .
ruff format --check .
python -m pytest -v
```

Generate a coverage report:

```bash
python -m pytest --cov=cmwhisper --cov-report=term-missing
```

## Continuous Integration

GitHub Actions automates dependency validation, linting, formatting checks, testing, and coverage reporting.

## Research Resources

- [Hugging Face Model](https://huggingface.co/fayez94/whisper-medium_codeMixed_ASR)
- [Bangla-English ASR Dataset](https://huggingface.co/datasets/fayez94/code-mixed-bangla-english-asr)
- [Research Web Application](https://huggingface.co/spaces/fayez94/Bangla-English-ASR) — Private

## Research Team

- Mohammad Fayez Ullah
- Udoy Das
- Hasan Murad
- Mynul Hasan

Department of Computer Science and Engineering
Chittagong University of Engineering & Technology (CUET), Bangladesh.

## Limitations

- Limited speaker diversity and dataset size.
- Independent evaluation and dataset split verification remain necessary.
- Normalized evaluation results should not be interpreted as improvements from additional model training.
- Exact deployment checkpoint verification remains pending.

## Citation

Please refer to `CITATION.cff` once the research citation metadata is finalized.

## Project Status

Active research and software engineering development.

Original research: 2024
Research recovery and engineering improvements: 2026
