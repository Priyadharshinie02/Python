
age = int(input())
badge = int(input())

if badge != 1:
    print("Badge required")
elif age >= 18:
    print("Access granted")
else:
    print("Age requirement not met")
