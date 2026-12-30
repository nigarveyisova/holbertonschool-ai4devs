## Bug 1 - bug1_fixed.py
- **Command**: `python3 bug1_fixed.py`
- **Test Case 1 Input**: `[1, 2, 3, 4, 5], n=3` | **Expected**: `[3, 4, 5]` | **Actual**: `[3, 4, 5]` (PASS)
- **Test Case 2 Input**: `[1, 2, 3, 4, 5], n=5` | **Expected**: `[1, 2, 3, 4, 5]` | **Actual**: `[1, 2, 3, 4, 5]` (PASS)
- **Execution Output**: `[3, 4, 5]` (assertions passed, exit code 0)
- **Manual Tweaks**: Replaced `len(items) - n + 1` with `max(0, len(items) - n)` and slice return.

## Bug 2 - bug2_fixed.js
- **Command**: `node bug2_fixed.js`
- **Test Case 1 Input**: `[12.5, 5.0, -2.0, 8.75]` | **Expected**: `Total: 26.25` | **Actual**: `Total: 26.25` (PASS)
- **Execution Output**: `Total: 26.25` (exit code 0)
- **Manual Tweaks**: Added missing closing `)` in the `for` loop header.

## Bug 3 - bug3_fixed.py
- **Command**: `python3 bug3_fixed.py`
- **Test Case 1 Input**: `[85, 90, 78]` | **Expected**: `84.33` | **Actual**: `84.33` (PASS)
- **Test Case 2 Input**: `[]` | **Expected**: `0.0` | **Actual**: `0.0` (PASS)
- **Execution Output**: `Average: 84.33333333333333`, `Empty average: 0.0` (assertions passed, exit code 0)
- **Manual Tweaks**: Added empty-list guard before division.

## Bug 4 - bug4_fixed.js
- **Command**: `node bug4_fixed.js`
- **Test Case 1 Input**: `[-10, -3, -25, -7]` | **Expected**: `Max temp: -3` | **Actual**: `Max temp: -3` (PASS)
- **Test Case 2 Input**: `[]` | **Expected**: `null` | **Actual**: `null` (PASS)
- **Execution Output**: `Max temp: -3` (exit code 0)
- **Manual Tweaks**: Initialized `max` to `numbers[0]` and added empty-array check.

## Bug 5 - bug5_fixed.c
- **Command**: `gcc -Wall -Wextra -Werror bug5_fixed.c -o bug5_fixed && ./bug5_fixed`
- **Test Case 1 Input**: `part=18, whole=20` | **Expected**: `Success rate: 90.00%` | **Actual**: `Success rate: 90.00%` (PASS)
- **Test Case 2 Input**: `part=18, whole=0` | **Expected**: `0.00%` | **Actual**: `0.00%` (PASS)
- **Execution Output**: `Success rate: 90.00%` (exit code 0)
- **Manual Tweaks**: Cast `part` to `double` before division and ensured `#include <stdio.h>`.
