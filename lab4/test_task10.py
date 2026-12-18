import pytest
from task10 import divide_elements


def test_positive():
    assert divide_elements([10, 20, 30], 2) == [5, 10, 15]


def test_negative_and_floats():
    assert divide_elements([-6.0, 3.0, -1.5], -1.5) == pytest.approx([4.0, -2.0, 1.0])


def test_zero_division():
    with pytest.raises(ValueError):
        divide_elements([1, 2, 3], 0)