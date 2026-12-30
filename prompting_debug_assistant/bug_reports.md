# Bug Reports

## Bug Report - bug1.py
- **File**: `bug1.py` (fixed: `bug_fixes/bug1_fixed.py`)
- **Summary**: Off-by-one error when returning the last `n` items of a list.
- **Root Cause**: Computing `start = len(items) - n + 1` shifted the window right by one element, skipping the first expected item when `n <= len(items)`.
- **Resolution**: AI suggested using `max(0, len(items) - n)` and slicing. Manual edit: returned `items[start:]` directly and added `assert` checks for `n=3` and `n=5`.
- **Lesson Learned**: Off-by-one bugs rarely show up on trivial examples; always test boundary inputs like `n == len(items)` and `n <= 0`.

## Bug Report - bug2.js
- **File**: `bug2.js` (fixed: `bug_fixes/bug2_fixed.js`)
- **Summary**: Syntax error in the `for` loop header preventing execution.
- **Root Cause**: Missing closing parenthesis `)` in `for (let i = 0; i < prices.length; i++ {`.
- **Resolution**: AI identified the missing `)` before `{`. Manual edit: fixed the header to `for (let i = 0; i < prices.length; i++)` and verified output with `node`.
- **Lesson Learned**: Syntax errors fail fast, so keep reproduction commands handy and verify formatting before moving to logic checks.

## Bug Report - bug3.py
- **File**: `bug3.py` (fixed: `bug_fixes/bug3_fixed.py`)
- **Summary**: Unhandled `ZeroDivisionError` when computing the average of an empty list.
- **Root Cause**: Dividing `total` by `len(numbers)` without checking whether `numbers` is empty.
- **Resolution**: AI recommended an empty-list guard. Manual edit: returned `0.0` when `not numbers`, used `sum(numbers) / len(numbers)`, and added assertions for both non-empty and empty inputs.
- **Lesson Learned**: Always guard denominators and empty collections at function entry points.

## Bug Report - bug4.js
- **File**: `bug4.js` (fixed: `bug_fixes/bug4_fixed.js`)
- **Summary**: Logical error returning `0` when all numbers in the array are negative.
- **Root Cause**: Initializing `max` to `0` set an invalid baseline higher than every negative element in `[-10, -3, -25, -7]`.
- **Resolution**: AI suggested initializing `max` from the first element. Manual edit: added an empty/null array guard returning `null`, initialized `max = numbers[0]`, and started the loop at index `1`.
- **Lesson Learned**: Never hardcode sentinel values like `0` for min/max reductions; anchor to input data or handle empty cases explicitly.

## Bug Report - bug5.c
- **File**: `bug5.c` (fixed: `bug_fixes/bug5_fixed.c`)
- **Summary**: Misuse of data types causing percentage calculation to truncate to `0.00%`.
- **Root Cause**: Integer division in `(part / whole) * 100.0` evaluated `18 / 20` as `0` before multiplying by `100.0`.
- **Resolution**: AI suggested casting to `double`. Manual edit: used `((double)part / whole) * 100.0`, kept the `whole == 0` guard, and verified `#include <stdio.h>` compiles cleanly with `-Wall -Wextra -Werror`.
- **Lesson Learned**: In C, implicit type promotion happens per subexpression—cast operands before division, not after.
