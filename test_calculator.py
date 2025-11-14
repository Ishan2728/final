# Import the functions we want to test
from calculator import add, subtract

# Pytest functions must start with 'test_'
def test_add_positive_numbers():
    # Assertions are the core of testing. If this fails, the test fails.
    assert add(5, 3) == 8

def test_subtract_negative_result():
    # Test a case where the result is negative
    assert subtract(10, 15) == -5

def test_add_zero():
    # Test an edge case
    assert add(10, 0) == 10