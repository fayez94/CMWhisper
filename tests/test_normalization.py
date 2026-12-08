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


from cmwhisper.normalization import normalize_text_v2


def test_v2_case_and_punctuation():
    assert normalize_text_v2("HELLO, World!") == "hello world"


def test_v2_hyphen():
    assert normalize_text_v2("code-mixed") == "code mixed"


def test_v2_code_mixed():
    assert normalize_text_v2("আমি COMPUTER ব্যবহার করি।") == "আমি computer ব্যবহার করি"


def test_v2_unicode():
    assert normalize_text_v2("e\u0301") == "é"


def test_v2_empty():
    assert normalize_text_v2("") == ""
