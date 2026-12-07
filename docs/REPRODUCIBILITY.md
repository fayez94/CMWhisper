# Research Reproducibility

## 1. Project Overview

CMWhisper is a Bangla-English code-mixed automatic
speech recognition research project based on Whisper.

The project includes historical model recovery,
comparative evaluation, text normalization,
dataset optimization, and application deployment.

## 2. Environment Setup

Clone the repository:

    git clone https://github.com/fayez94/CMWhisper.git
    cd CMWhisper

Create and activate a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate
    python -m pip install --upgrade pip
    python -m pip install -r requirements.txt
    python -m pip install -e .

## 3. Research Resources

- Model: https://huggingface.co/fayez94/whisper-medium_codeMixed_ASR
- Dataset: https://huggingface.co/datasets/fayez94/code-mixed-bangla-english-asr
- Application: https://huggingface.co/spaces/fayez94/Bangla-English-ASR

The application is currently private.

## 4. Evaluation Protocol

The 2026 evaluation compared three checkpoints:

- Whisper Small
- Whisper Medium (Step 4000)
- Whisper Medium (Step 7500)

Each checkpoint was evaluated using 100 recovered
test samples under three scoring protocols:

- Raw evaluation
- Normalization V1
- Normalization V2

Evaluation metrics include:

- Word Error Rate (WER)
- Character Error Rate (CER)
- Average inference time
- Relative error reduction

No additional model training was performed during
the comparative evaluation.

## 5. Research Artifacts

- `results/`: Experimental results and comparisons.
- `figures/`: Performance visualization.
- `configs/`: Recovered historical training parameters.
- `evaluation/`: Evaluation and comparison scripts.
- `docs/environment_2026.json`: Recorded recovery environment.
- `docs/requirements_evaluation.txt`: Recorded dependencies.

The recorded recovery environment is not necessarily
identical to the original GPU evaluation environment.

## 6. Application Execution

    python app/app.py

## 7. Software Verification

    python -m pip check
    ruff check .
    ruff format --check .
    python -m pytest -q

## 8. Reproducibility Limitations

- Exact checkpoint revisions require final verification.
- Original evaluation hardware requires confirmation.
- Test-set independence requires further verification.
- Historical and current evaluation protocols may differ.
- Exact normalization rules must be reconciled with
  the original evaluation implementation.

The archived results support research inspection,
but complete numerical reproduction remains pending.
