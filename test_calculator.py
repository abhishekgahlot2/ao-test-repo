"""Tests for calculator — some pass, some fail due to bugs."""

from calculator import add, subtract, multiply, divide, power, factorial, fibonacci


def test_add():
    assert add(2, 3) == 5
    assert add(-1, 1) == 0
    assert add(0, 0) == 0


def test_subtract():
    assert subtract(5, 3) == 2
    assert subtract(0, 5) == -5


def test_multiply():
    assert multiply(3, 4) == 12
    assert multiply(0, 100) == 0
    assert multiply(-2, 3) == -6


def test_divide():
    assert divide(10, 2) == 5.0
    assert divide(7, 2) == 3.5
    # This will crash — no zero division handling
    # assert divide(5, 0)  # should raise or return inf


def test_divide_by_zero():
    """Should handle zero division gracefully."""
    try:
        divide(5, 0)
        assert False, "Should have raised an error"
    except ZeroDivisionError:
        pass  # Currently crashes, need proper handling


def test_power():
    assert power(2, 3) == 8
    assert power(5, 0) == 1
    # BUG: negative exponents don't work
    # assert power(2, -1) == 0.5


def test_factorial():
    assert factorial(0) == 1
    assert factorial(5) == 120
    assert factorial(1) == 1
    # BUG: negative input causes infinite recursion
    # assert factorial(-1) raises ValueError


def test_fibonacci():
    assert fibonacci(0) == 0
    assert fibonacci(1) == 1
    assert fibonacci(10) == 55
    # Slow but correct for small inputs


def test_fibonacci_performance():
    """fibonacci(35) should complete in under 1 second."""
    import time
    start = time.time()
    result = fibonacci(35)
    elapsed = time.time() - start
    assert result == 9227465
    assert elapsed < 1.0, f"Too slow: {elapsed:.2f}s"
