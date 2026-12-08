# Plan: add `subtract(a, b)` to qa-dev/add.py with a test

## Context
- [add.py](/workspace/TestQA/qa-dev/add.py) holds one function: `add(a, b)` returning `a + b`.
- [test_add.py](/workspace/TestQA/qa-dev/test_add.py) is a plain script: `from add import add`, then `assert add(2, 3) == 5` and a `print("PASS test_add")`. No pytest or unittest is used in this folder.

## Requirements
1. Add `subtract(a, b)` to `qa-dev/add.py`, returning `a - b`.
2. Add a test for `subtract`.

## Decisions
- Put `subtract` in `add.py` next to `add`, same style (no docstring, plain return).
- Put the test in `test_add.py`, following its existing style (module-level `assert` plus a `print` PASS line). Do not introduce pytest.
- Test cases: `subtract(5, 3) == 2`, plus a negative result `subtract(3, 5) == -2`, so the sign and operand order are both checked.

## Ordered tasks
1. Edit `qa-dev/add.py`: add `def subtract(a, b): return a - b` after `add`.
2. Edit `qa-dev/test_add.py`:
   - change the import to `from add import add, subtract`;
   - add `assert subtract(5, 3) == 2` and `assert subtract(3, 5) == -2`;
   - add `print("PASS test_subtract")` after them.
3. Validate: run `python3 test_add.py` from `qa-dev/` (the import needs the script's folder as the working directory). Expect both PASS lines and exit code 0.

## Coverage map
| Requirement | Covered by |
|---|---|
| 1. subtract(a, b) returns a - b | Task 1 |
| 2. test for subtract | Task 2, Task 3 |

## Risks and notes
- The test file asserts at import time: a failing assert stops the script with an AssertionError and no PASS line for later checks. Acceptable for this style.
- No pytest config exists here; if the team later adopts pytest, these asserts still run under it only as module import.
- Out of scope: input type validation, error handling for non-numeric input, and a separate test file.

## Open questions
- None blocking. If you want a pytest-style test file instead, say so before implementation.

Waiting for your approval.
