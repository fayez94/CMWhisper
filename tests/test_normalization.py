from cmwhisper.normalization import normalize_basic


def test_lowercase():
    assert normalize_basic("HELLO World") == "hello world"


def test_whitespace():
    assert normalize_basic("  hello   world  ") == "hello world"


def test_code_mixed_text():
    assert normalize_basic("আমি  COMPUTER ব্যবহার করি") == ("আমি computer ব্যবহার করি")


def test_unicode():
    assert normalize_basic("e\u0301") == "é"


def test_empty_text():
    assert normalize_basic("") == ""
