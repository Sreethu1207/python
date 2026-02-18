def recursive_sum(n):
    if n <= 1:
        return n
    else:
        total = n + recursive_sum(n - 1)
        return total


print(recursive_sum(10))


def recursive_digit(n):
    if n==0:
        return 0
    else:
        return 1+recursive_digit(n//10)


print(recursive_digit(12345))