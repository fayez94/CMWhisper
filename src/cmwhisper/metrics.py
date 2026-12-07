"""Evaluation metrics for CMWhisper."""

from jiwer import cer, wer


def calculate_wer(reference: str, prediction: str) -> float:
    """Calculate word error rate as a percentage."""
    return wer(reference, prediction) * 100


def calculate_cer(reference: str, prediction: str) -> float:
    """Calculate character error rate as a percentage."""
    return cer(reference, prediction) * 100
