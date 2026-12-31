import pytest
from app import add, safe_divide


def test_add_positive():
    assert add(2, 3) == 6


def test_add_negative():
    assert add(-2, 3) == 1


def test_safe_divide():
    assert safe_divide(10, 2) == 5


def test_divide_by_zero():
    with pytest.raises(ValueError, match="must not be zero"):
        safe_divide(10, 0)