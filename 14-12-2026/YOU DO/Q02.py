active_ids = {"V01", "V02", "V04"}

print("Initial IDs:")
for i in active_ids:
    print(i)

active_ids.add("V03")

active_ids.update({"V04", "V05"})

active_ids.remove("V02")

active_ids.discard("V09")

print("Final IDs:", active_ids)
print("Final Count:", len(active_ids))