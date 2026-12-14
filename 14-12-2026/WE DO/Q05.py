fees = {
    "Python": 2500,
    "C++": 2000,
    "SQL": 1800
}

print("--- All Course Fees ---")
for course, fee in fees.items():
    print(f"{course}: {fee}")

print("\nCourse names:", list(fees.keys()))
print("Course fees:", list(fees.values()))

java_fee = fees.get("Java", "Not offered")
print("\nJava:", java_fee)

fees.update({"Python": 2700, "Git": 1200})

sql_fee = fees.pop("SQL")
print(f"\nRemoved SQL (previous fee: {sql_fee})")


del fees["C++"]

print("\n--- Final Entries ---")
for course, fee in fees.items():
    print(f"{course}: {fee}")