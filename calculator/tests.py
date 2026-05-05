import pytest
from main import sum_of_digits

def test_single_digit():
    assert sum_of_digits(5) == 5

def test_multiple_digits():
    assert sum_of_digits(123) == 6

def test_zero():
    assert sum_of_digits(0) == 0

def test_large_number():
    assert sum_of_digits(9876543210) == 45

def test_invalid_input_string():
    with pytest.raises(ValueError, match="Input must be a non-negative integer."):
        sum_of_digits("abc")

def test_invalid_input_negative():
    with pytest.raises(ValueError, match="Input must be a non-negative integer."):
        sum_of_digits(-123)

def test_invalid_input_float():
    with pytest.raises(ValueError, match="Input must be a non-negative integer."):
        sum_of_digits(12.3)
