stock = {
    "marker": 8,
    "notebook": 12,
    "ruler": 5,
    "folder": 4
}

print("Starting Keys:", stock.keys())
print("Starting Quantities:", stock.values())

stock.update({
    "marker": 10,
    "eraser": 6
})

print("Stapler Quantity:", stock.get("stapler", 0))

removed = stock.pop("ruler")
print("Removed Ruler Quantity:", removed)

del stock["folder"]

total = 0
count = 0

print("Final Stock:")

for item, quantity in stock.items():
    print(item, ":", quantity)

    total = total + quantity

    if quantity < 10:
        count = count + 1

print("Total Quantity:", total)
print("Items with fewer than 10 units:", count)