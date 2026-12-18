# Terminal Toolkit

A lightweight command-line multi-tool built with Python.

Developed during Week 01, Day 06 of the INTERN.EXE
ALPHA internship program.

## Version

0.1.0

## Features

### 1. Unit Converter

Supports six unit conversions:

- Celsius to Fahrenheit (c2f)
- Fahrenheit to Celsius (f2c)
- Kilometers to miles (km2mi)
- Miles to kilometers (mi2km)
- Kilograms to pounds (kg2lb)
- Pounds to kilograms (lb2kg)

### 2. Tip Calculator

- Calculates the tip amount.
- Calculates the total bill.
- Splits the bill between multiple people.
- Supports comma-separated bill amounts.
- Rejects zero and negative people counts.

### 3. Text Statistics

- Character count with spaces
- Character count without spaces
- Word count
- Average word length
- Longest word
- Estimated sentence count
- Estimated reading time

## Technologies

- Python 3.14+
- uv
- Bash
- Git and GitHub
- Visual Studio Code

## Requirements

- Python 3.14 or later
- uv package manager

No additional third-party Python packages are required.

## Installation

Clone the repository:

```bash
git clone https://github.com/imkiyanaz/intern-alpha.git
```

Navigate to the project directory:

```bash
cd intern-alpha/week-01/day-6-project/terminal-toolkit
```

Prepare the environment:

```bash
uv sync
```

## How to Run

```bash
uv run toolkit.py
```

## Example Session

```text
========================================
         terminal-toolkit v0.1.0
========================================

[1] Unit converter
[2] Tip calculator
[3] Text stats
[q] Quit

> 1

--- Unit converter ---
Options: c2f, f2c, km2mi, mi2km, kg2lb, lb2kg
Conversion: c2f
Value: 37
37.00 C = 98.60 F
```
## Screenshots

### Main Menu

![Main Menu](docs/menu.png)

### Unit Converter

![Unit Converter](docs/converter.png)

### Tip Calculator

![Tip Calculator](docs/tip.png)

### Text Statistics

![Text Statistics](docs/text_stats.png)

## Testing

The project includes manual testing and automated
chaos testing.

### Manual Testing - Initial Version

- Total: 12
- Passed: 10
- Failed: 2

### Chaos Testing

| Stage | Passed | Failed | Pass Rate |
|---|---:|---:|---:|
| Before hardening | 7 | 7 | 50% |
| After first fix | 9 | 5 | 64.29% |
| After second fix | 10 | 4 | 71.43% |

Run the automated tests:

```bash
bash chaos.sh
```

See [TESTING.md](TESTING.md) for detailed test results.

## Bug Fixes

### Bug 01 - Invalid People Count

Added validation to prevent division by zero
and negative per-person results.

### Bug 02 - Comma-separated Bill Amount

Added input normalization to support amounts
such as 1,000 and 1,250,000.

Both bugs were addressed in separate Git commits.

See the repository [BUGLOG.md](../../../BUGLOG.md)
for detailed debugging records.

## Known Limitations

- Non-numeric input may cause a ValueError.
- Exception handling is planned for Week 04.
- Persian digits are not supported as menu choices.
- Extremely large numbers may produce infinity.
- NaN values are not rejected.
- Incorrect comma placement is not validated.
- Punctuation is included in word length.
- Sentence counting is approximate.
- Reading time assumes 200 words per minute.

## Future Improvements

- Exception handling
- Improved input validation
- Persian digit normalization
- Improved text tokenization
- Reusable functions
- Automated Python unit tests

## What I Learned

- Python variables and data types
- Conditional statements
- While loops
- Nested conditions
- String manipulation
- Numeric formatting
- Input validation
- Manual and automated testing
- Debugging and regression testing
- Git and conventional commits
- Project documentation