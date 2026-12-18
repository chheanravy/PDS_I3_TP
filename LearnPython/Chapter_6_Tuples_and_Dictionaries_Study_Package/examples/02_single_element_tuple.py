"""6.1.1 — A one-item tuple needs a trailing comma."""
not_a_tuple = ("home")
one_item_tuple = ("home",)
print("Without comma:", type(not_a_tuple).__name__)
print("With comma:", type(one_item_tuple).__name__)
print("One-item tuple:", one_item_tuple)
