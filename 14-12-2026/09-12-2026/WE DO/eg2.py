
a = 5

for row in range(1, a+1):

    for col in range(1, a+1):

        if col <= a-row:
            print(" ", end="")
        else:
            print("*", end=" ")

    print()
