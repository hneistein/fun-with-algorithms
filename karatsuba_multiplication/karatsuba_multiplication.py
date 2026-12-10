def karatsuba(x: int, y: int) -> int:
    # Base case: if either number is a single digit, multiply directly
    if x < 10 or y < 10:
        return x * y

    # Find the length of the longer number and calculate the split point m
    m = max(len(str(x)), len(str(y))) // 2

    # Split both numbers around 10^m
    power_of_10 = 10 ** m
    a, b = divmod(x, power_of_10)
    c, d = divmod(y, power_of_10)

    # Three recursive multiplications
    p1 = karatsuba(a, c)
    p2 = karatsuba(b, d)
    p3 = karatsuba(a + b, c + d)

    # Combine the results
    middle = p3 - p1 - p2
    return (p1 * (10 ** (2 * m))) + (middle * power_of_10) + p2

x = int(input("Enter a whole number greater than or equal to 10: "))
y = int(input("Enter another whole number greater than or equal to 10: "))

print(f"\nThe answer is {karatsuba(x, y)}")