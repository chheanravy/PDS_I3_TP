"""6.2.2 Accessing Values — Use a key or get()."""
student = {"name": "John", "age": 27}
print("Name using []:", student["name"])
print("Age using []:", student["age"])
print("Name using get():", student.get("name"))
print("Missing key using get():", student.get("address"))
print("Missing key with default:", student.get("address", 0))

# student["address"] would raise KeyError because that key is absent.
