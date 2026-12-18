# Manual Test Plan - terminal-toolkit

- Version: 0.1.0
- Python: 3.14.10
- OS: macOS
- Test type: Manual testing

## Test Results

| ID | Tool | Input | Expected | Actual | Status |
|---|---|---|---|---|---|
| 01 | Menu | x | Invalid option message | 'x' is not a valid option. | PASS |
| 02 | Menu | Q | Goodbye message and exit | Goodbye from terminal-toolkit. Keep shipping! | PASS |
| 03 | Converter | c2f, 100 | 212.00 F | 212.00 F | PASS |
| 04 | Converter | f2c, -40 | -40.00 C | -40.00 C | PASS |
| 05 | Converter | km2mi, 42.195 | 26.22 mi | 26.22 mi | PASS |
| 06 | Converter | kg2lb, 0 | 0.00 lb | 0.00 lb | PASS |
| 07 | Tip | 100000, 15, 3 | Per person: 38,333.33 | Per person: 38,333.33 | PASS |
| 08 | Tip | 50000, 0, 1 | Tip: 0.00 | Tip: 0.00 | PASS |
| 09 | Text | hello world | 2 words, 11 chars | 2 words, 11 chars | PASS |
| 10 | Text | سلام دنیا | 2 words, 9 chars, no crash | 2 words, 9 chars, no crash | PASS |
| 11 | Converter | c2f, abc | Graceful error handling | ValueError | FAIL |
| 12 | Tip | 100000, 10, 0 | Graceful error handling | ZeroDivisionError | FAIL |

## Summary

- Total tests: 12
- Passed: 10
- Failed: 2
- Pass rate: 83.33%
- Bugs identified: 2

## Failed Test Details

### Test 11 - Non-numeric input

Input:
- Tool: Unit converter
- Conversion: c2f
- Value: abc

Actual error:

    ValueError: could not convert string to float: 'abc'

Root cause:

The program attempts to convert a non-numeric
string to a floating-point number without
validating the input.

Status: Open

### Test 12 - Division by zero

Input:
- Tool: Tip calculator
- Bill: 100000
- Tip percent: 10
- People: 0

Actual error:

    ZeroDivisionError: float division by zero

Root cause:

The program divides the total bill by the number
of people without checking whether the value
is greater than zero.

Status: Open

## Known Limitations

- Non-numeric input may cause a ValueError.
- Zero people causes a ZeroDivisionError.
- Punctuation is included in word length.
- Sentence counting is based on punctuation marks.
- Reading time is estimated at 200 words per minute.

## Conclusion

All ten regular test cases passed successfully.
Two invalid input cases caused the application
to crash.

These issues will be investigated during the
chaos testing and hardening phase.