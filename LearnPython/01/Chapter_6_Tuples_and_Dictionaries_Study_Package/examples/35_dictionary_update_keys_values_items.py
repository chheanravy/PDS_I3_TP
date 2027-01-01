"""6.2.7 — update(), keys(), values() and items()."""
student = {"name": "John", "age": 27}
student.update({"age": 30, "city": "Phnom Penh"})

print("Dictionary:", student)
print("Keys:", list(student.keys()))
print("Values:", list(student.values()))
print("Items:", list(student.items()))
