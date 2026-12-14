s=input("Enetr the Upper Case Code : ")
print(s)
match(s):
    case "PY":
        print("Python")
    case "JV":
        print("Java")
    case "DB":
        print("Databases")
    case _:
        print("Unknown")

