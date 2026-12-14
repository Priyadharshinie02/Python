n = int(input("Enter a number: "))

temp = n
total = 0
product = 1

while temp > 0:
    digit = temp % 10

    total = total + digit
    product = product * digit

    temp = temp // 10

if total == product:
    print("Spy number")
else:
    print("Not a Spy number")