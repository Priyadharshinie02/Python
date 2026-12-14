n = int(input("Enter a number: "))

temp = n
total = 0

while temp > 0:
    digit = temp % 10
    total = total + digit
    temp = temp // 10

if n % total == 0:
    print("Harshad number")
else:
    print("Not a Harshad number")