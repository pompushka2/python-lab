import pytest
from task9 import word_frequency


@pytest.fixture
def sample_text():
    return "Cat, cat! The CAT sat on the mat."


def test_words(sample_text):
    assert word_frequency(sample_text) == {
        "cat": 3,
        "the": 2,
        "sat": 1,
        "on": 1,
        "mat": 1,
    }


def test_punct_only():
    assert word_frequency("... ---") == {}


def test_empty():
    assert word_frequency("") == {}