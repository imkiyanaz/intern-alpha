#!/usr/bin/env bash

cd "$(dirname "$0")" || exit 1

passed=0
failed=0
total=0

run_test() {
    local name="$1"
    local inputs="$2"
    local expected="$3"

    total=$((total + 1))

    echo "========================================"
    echo "TEST $total: $name"
    echo "Expected: $expected"

    output=$(printf '%b' "$inputs" | uv run toolkit.py 2>&1)
    status=$?

    echo "Actual:"
    echo "$output"
    echo "Exit code: $status"

    if [ "$status" -eq 0 ] && echo "$output" | grep -Fq "$expected"; then
        echo "RESULT: PASS"
        passed=$((passed + 1))
    else
        echo "RESULT: FAIL"
        failed=$((failed + 1))
    fi

    echo
}

run_test "Empty menu input" \
    "\nq\n" \
    "is not a valid option."

run_test "Empty conversion option" \
    "1\n\n10\nq\n" \
    "Unknown conversion:"

run_test "Uppercase and spaces" \
    "1\n C2F \n37\n Q \n" \
    "98.60 F"

run_test "Persian menu digit" \
    "۱\nc2f\n37\nq\n" \
    "98.60 F"

run_test "Persian numeric input" \
    "1\nc2f\n۳۷\nq\n" \
    "98.60 F"

run_test "Bill with thousands separator" \
    "2\n1,000\n10\n2\nq\n" \
    "Per person: 550.00"

run_test "Non-numeric conversion value" \
    "1\nc2f\nabc\nq\n" \
    "Invalid numeric input."

run_test "Zero people" \
    "2\n100000\n10\n0\nq\n" \
    "People must be greater than zero."

run_test "Negative people" \
    "2\n100000\n10\n-2\nq\n" \
    "People must be greater than zero."

run_test "Extremely large number" \
    "1\nc2f\n1e308\nq\n" \
    "Result must be finite."

run_test "NaN input" \
    "1\nkg2lb\nnan\nq\n" \
    "Value must be finite."

run_test "Empty text" \
    "3\n\nq\n" \
    "Words: 0"

run_test "Whitespace-only text" \
    "3\n \nq\n" \
    "Words: 0"

run_test "Persian text with half-spaces" \
    "3\nمی‌روم به کتاب‌خانه\nq\n" \
    "Words: 3"

echo "========================================"
echo "CHAOS TEST SUMMARY"
echo "========================================"
echo "Total: $total"
echo "Passed: $passed"
echo "Failed: $failed"
echo "========================================"

if [ "$failed" -gt 0 ]; then
    exit 1
fi

exit 0