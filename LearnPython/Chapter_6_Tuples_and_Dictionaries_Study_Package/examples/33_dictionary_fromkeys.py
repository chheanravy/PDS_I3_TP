"""6.2.7 — fromkeys() creates a dictionary from a sequence of keys."""
keys = ("lang", "chap", "program")
without_value = dict.fromkeys(keys)
with_value = dict.fromkeys(keys, 10)
print("Default values:", without_value)
print("Value 10 for each key:", with_value)
