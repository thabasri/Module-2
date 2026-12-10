from math import factorial

rows = int(input("Enter number of rows: "))

for n in range(rows):
    for j in range(rows - n + 1):
        print(end=" ")
    for k in range(n + 1):
        print(factorial(n) // (factorial(k) * factorial(n - k)), end=" ")
    print()
