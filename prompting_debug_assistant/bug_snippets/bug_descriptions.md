## Bug 1 - bug1.py
**Intended Behavior**: Return the last n items of a list.
**Issue Type**: Off-by-one error.
**Notes**: The function fails when n == len(items).

## Bug 2 - bug2.js
**Intended Behavior**: Sum all positive prices in an array.
**Issue Type**: Syntax error.
**Notes**: Missing closing parenthesis in the for-loop header.

## Bug 3 - bug3.py
**Intended Behavior**: Calculate the average of a list of numbers safely.
**Issue Type**: Runtime exception.
**Notes**: Dividing by len(numbers) raises ZeroDivisionError when the input list is empty.

## Bug 4 - bug4.js
**Intended Behavior**: Return the largest number in an array.
**Issue Type**: Logical error.
**Notes**: Initializing max to 0 fails when all numbers are negative.

## Bug 5 - bug5.c
**Intended Behavior**: Calculate percentage as a floating-point value.
**Issue Type**: Misuse of data types.
**Notes**: Integer division truncates part / whole to 0 before multiplying.
