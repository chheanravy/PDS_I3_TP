"""6.2.7 — get() reads safely; setdefault() can insert a missing key."""
student = {"name": "John", "age": 27}
print("get age:", student.get("age"))
print("get missing key:", student.get("address"))
print("get missing with default:", student.get("address", "Not provided"))

print("setdefault existing:", student.setdefault("age", 0))
print("setdefault missing:", student.setdefault("code", "N/A"))
print("Updated dictionary:", student)
