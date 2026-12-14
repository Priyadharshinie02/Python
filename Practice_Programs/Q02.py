total = 0

for i in range(10):
    num = int(input("Enter a number: "))

    if num > 0:
        total = total + num

print("Sum of positive numbers:", total)