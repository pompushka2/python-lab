import pytest
from task4 import is_pangram


@pytest.mark.parametrize(
    "phrase",
    [
        "The quick brown fox jumps over the lazy dog",
        "Pack my box with five dozen liquor jugs.",
        "Sphinx of black quartz, judge my vow!",
        "THE QUICK BROWN FOX JUMPS OVER THE LAZY DOG",
    ],
)
def test_classic_pangrams(phrase):
    assert is_pangram(phrase) is True


@pytest.mark.parametrize(
    "phrase",
    [
        "The quick brown fox jumps over the lazy do",  # нет 'g'
        "Pack my box with five dozen liquor jug",     # нет 's'
        "The quick brown fx jumps over the lazy do",  # нет 'o' и 'g'
    ],
)
def test_missing_letters(phrase):
    assert is_pangram(phrase) is False


@pytest.mark.parametrize(
    "phrase",
    [
        "",
        "   ",
        "\n\t",
    ],
)
def test_empty_and_whitespace(phrase):
    assert is_pangram(phrase) is False


def test_special_characters_and_numbers():
    assert is_pangram("12345!@#$%^&*()_+-=[]{}|;':\",./<>?") is False
    assert is_pangram("Waltz, bad nymph, for quick jigs vex! 12345 $$@@") is True