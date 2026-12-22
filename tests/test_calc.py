import pytest

from calc import add, bmi


def test_add():
    assert add(2, 3) == 5


def test_bmi():
    assert bmi(70, 1.75) == 22.9


def test_bmi_zero_height():
    with pytest.raises(ValueError):
        bmi(70, 0)
