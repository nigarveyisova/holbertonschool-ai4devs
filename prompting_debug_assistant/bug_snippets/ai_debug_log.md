## Bug 1 - bug1.py
**AI Diagnosis**: Starting the range at `len(items) - n + 1` shifts the window by one and skips the first expected item when `n <= len(items)`.
**Suggested Fix**: Use `start = max(0, len(items) - n)` (or `items[-n:]`).
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.

## Bug 2 - bug2.js
**AI Diagnosis**: The `for` loop header is missing its closing parenthesis `)` before `{`, causing a syntax error.
**Suggested Fix**: Change `for (let i = 0; i < prices.length; i++ {` to `for (let i = 0; i < prices.length; i++) {`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.

## Bug 3 - bug3.py
**AI Diagnosis**: Dividing `total` by `len(numbers)` raises `ZeroDivisionError` when an empty list `[]` is passed.
**Suggested Fix**: Guard with `if not numbers: return 0` (or `return None`) before dividing.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.

## Bug 4 - bug4.js
**AI Diagnosis**: Initializing `max` to `0` fails on arrays containing only negative numbers, returning `0` instead of the largest negative value.
**Suggested Fix**: Initialize `max` to `numbers[0]` after checking that the array is non-empty.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.

## Bug 5 - bug5.c
**AI Diagnosis**: Integer division in `(part / whole) * 100.0` truncates `part / whole` to `0` before multiplying by `100.0`.
**Suggested Fix**: Cast to `double`, e.g. `((double)part / whole) * 100.0`.
**Alternative Fixes Tested**: None.
**Result**: Fix works as expected.
