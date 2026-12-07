from cmwhisper.metrics import calculate_cer, calculate_wer
from cmwhisper.normalization import normalize_basic


def test_normalized_evaluation():
    reference = "আমি computer ব্যবহার করি"
    prediction = "  আমি COMPUTER ব্যবহার করি  "

    reference = normalize_basic(reference)
    prediction = normalize_basic(prediction)

    assert calculate_wer(reference, prediction) == 0.0
    assert calculate_cer(reference, prediction) == 0.0
