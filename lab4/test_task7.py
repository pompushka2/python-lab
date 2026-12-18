from task7 import is_strong_password


def test_valid():
    assert is_strong_password("Str0ng!Pass") is True


def test_short():
    assert is_strong_password("S1!a") is False


def test_no_upper():
    assert is_strong_password("str0ng!pass") is False


def test_no_lower():
    assert is_strong_password("STR0NG!PASS") is False


def test_no_digit():
    assert is_strong_password("Strong!Pass") is False


def test_no_special():
    assert is_strong_password("StrongPass1") is False