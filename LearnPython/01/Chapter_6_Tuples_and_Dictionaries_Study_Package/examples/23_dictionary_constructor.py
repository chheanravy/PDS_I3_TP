"""6.2.1 — Create dictionaries with dict()."""
dict1 = dict({1: "red", 2: "yellow", 3: "green"})
dict2 = dict([(1, "red"), (2, "yellow"), (3, "green")])
dict3 = dict(one=1, two=2, three=3)

print("From dictionary:", dict1)
print("From pairs:", dict2)
print("From keyword arguments:", dict3)
