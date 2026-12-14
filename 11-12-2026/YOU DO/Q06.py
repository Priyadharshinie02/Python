names = ("John", "Mary", "David", "Anu")

search = input("Enter a name to search: ")

if search in names:
    print(search, "is present")
else:
    print(search, "is not present")