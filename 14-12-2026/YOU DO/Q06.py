n = int(input("Enter a number: "))

if n <= 1:
    print("Not a prime number")
else:
    count = 0

    for i in range(2, n):
        if n % i == 0:
            count = count + 1
            break

    if count == 0:
        print("Prime number")
    else:
        print("Not a prime number")