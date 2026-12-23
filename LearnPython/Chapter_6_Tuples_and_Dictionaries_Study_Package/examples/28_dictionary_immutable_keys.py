"""6.2.5 — Dictionary keys must be hashable; lists cannot be keys."""
valid = {
    "name": "John",
    10: "ten",
    (1, 2): "tuple key"
}
print("Valid keys:", valid)

try:
    invalid = {["Name"]: "John"}
except TypeError as error:
    print("Expected TypeError:", error)
