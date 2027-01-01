"""6.2.6 Operations — Traverse a dictionary using its keys."""
def print_dictionary(dictionary):
    for key in dictionary:
        print(key, dictionary[key])

values = {1: "a", 2: "b", 3: "c", 4: "d"}
print_dictionary(values)
