import pytest

from cmwhisper.metrics import calculate_cer, calculate_wer


def test_perfect_wer():
    assert calculate_wer("hello world", "hello world") == 0.0


def test_word_substitution():
    assert calculate_wer("I love machine learning", "I love deep learning") == 25.0


def test_perfect_cer():
    assert calculate_cer("hello", "hello") == 0.0


def test_character_substitution():
    assert calculate_cer("hello", "hallo") == pytest.approx(20.0)


def test_code_mixed_wer():
    assert calculate_wer("আমি computer ব্যবহার করি", "আমি laptop ব্যবহার করি") == 25.0
