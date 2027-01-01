"""Chapter 6 Program 7 — Demonstrate dictionary functions and operations (printed pp. 172–174).

Python 3 adaptation:
- cmp() and has_key() were removed from Python 3.
- Membership uses `key in dictionary`.
- items(), keys() and values() return view objects, so list() is used to display them.
- popitem() removes the most recently inserted pair in modern Python.
"""

def compare_dictionary_items(left, right):
    """A display helper for comparing dictionaries by their sorted item pairs."""
    left_items = sorted(left.items(), key=lambda item: str(item[0]))
    right_items = sorted(right.items(), key=lambda item: str(item[0]))
    if left_items < right_items:
        return -1
    if left_items > right_items:
        return 1
    return 0

def main():
    dictionary = {"Lang": "Python", "Chap": 6, "Topic": "Program"}
    print("Language:", dictionary["Lang"])
    print("Chapter:", dictionary["Chap"])

    dictionary["Chap"] = 8
    dictionary["Topic"] = "Dictionary topic"
    print("Updated chapter:", dictionary["Chap"])
    print("Updated topic:", dictionary["Topic"])

    del dictionary["Lang"]
    print("After deleting Lang:", dictionary)
    dictionary.clear()
    print("After clear():", dictionary)

    dict1 = {"Lang": "Python", "Chap": 11}
    dict2 = {"Lang": "c", "Chap": 15}
    dict3 = {"Lang": "java", "Chap": 35}
    dict4 = {"Lang": "perl", "Chap": 25}

    print("dict1:", dict1)
    print("dict2 language:", dict2["Lang"])

    print("Comparison helper results:")
    print(compare_dictionary_items(dict1, dict2))
    print(compare_dictionary_items(dict2, dict3))
    print(compare_dictionary_items(dict1, dict4))

    print("Length:", len(dict1))
    print("String representation:", str(dict1))
    print("Type:", type(dict1))

    dict1_copy = dict1.copy()
    print("Copied dictionary:", dict1_copy)

    keys = ("lang", "chap", "program")
    dict_from_keys = dict.fromkeys(keys)
    dict_with_default = dict.fromkeys(keys, 10)
    print("fromkeys with None:", dict_from_keys)
    print("fromkeys with 10:", dict_with_default)

    print("get Chap:", dict_with_default.get("chap"))
    print("get Education with default:", dict_with_default.get("education", "Never"))

    print("Does chap exist?:", "chap" in dict_with_default)
    print("Does Program exist?:", "Program" in dict_with_default)

    print("Items:", list(dict_with_default.items()))
    print("Keys:", list(dict_with_default.keys()))
    print("Values:", list(dict_with_default.values()))

    print("setdefault existing:", dict_with_default.setdefault("chap", None))
    print("setdefault missing:", dict_with_default.setdefault("new_key", None))
    print("After setdefault:", dict_with_default)

    dict_from_keys.update(dict2)
    print("After update:", dict_from_keys)

if __name__ == "__main__":
    main()
