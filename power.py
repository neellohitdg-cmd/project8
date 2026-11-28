base = int(input("Enter the number: "))
exponent = int(input("Enter a non-negative power: "))

if exponent < 0:
    print("The power must be a non-negative integer.")
else:
    result = 1
    for _ in range(exponent):
        result *= base

    print(f"{base}^{exponent} = {result}")
