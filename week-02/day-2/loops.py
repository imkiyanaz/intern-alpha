def sum_and_evens(n):
    total = 0
    evens = 0

    for i in range(1, n + 1):
        total += i

        if i % 2 == 0:
            evens += 1

    return total, evens


def first_multiple_after(k, start):
    n = start + 1

    while True:
        if n % k == 0:
            break

        n += 1

    return n


total, evens = sum_and_evens(100)

print("total:", total)
print("evens:", evens)
print("first multiple:", first_multiple_after(7, 50))