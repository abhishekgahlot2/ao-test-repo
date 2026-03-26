# AO Test Repo

Simple calculator module for testing Agent Orchestrator with Daytona runtime.

## Known Issues

- `divide()` crashes on zero division
- `power()` doesn't handle negative exponents
- `factorial()` crashes on negative input
- `fibonacci()` is too slow (no memoization)
- Missing functions: square_root, modulo, absolute_value, is_prime

## Run Tests

```bash
python -m pytest test_calculator.py -v
```
