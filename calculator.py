"""Simple calculator module — intentionally has bugs and missing features for AO agents to fix."""


def add(a, b):
    return a + b


def subtract(a, b):
    return a - b


def multiply(a, b):
    return a * b


def divide(a, b):
    # BUG: no zero division check
    return a / b


def power(a, b):
    # BUG: doesn't handle negative exponents correctly
    result = 1
    for _ in range(b):
        result *= a
    return result


def factorial(n):
    # BUG: no input validation, crashes on negative numbers
    if n == 0:
        return 1
    return n * factorial(n - 1)


def fibonacci(n):
    # BUG: very slow for large n (no memoization)
    if n <= 1:
        return n
    return fibonacci(n - 1) + fibonacci(n - 2)


# MISSING: square_root function
# MISSING: modulo function
# MISSING: absolute value function
# MISSING: is_prime function
