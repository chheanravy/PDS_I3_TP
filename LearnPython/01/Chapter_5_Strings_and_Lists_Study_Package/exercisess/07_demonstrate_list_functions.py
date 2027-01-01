"""Chapter 5 Program 7 — Demonstrate list functions and operations (pp. 137–141).

This is a Python 3 adaptation of the textbook's long demonstration program.
The removed Python 2 cmp() function is represented by compare_lists().
"""

def compare_lists(left, right):
    """Python 3 replacement for the old cmp(): return -1, 0 or 1."""
    if left < right:
        return -1
    if left > right:
        return 1
    return 0

def main():
    lst1 = ["java", "cloud", 1995, 2010]
    lst2 = [3, 6, 9, 12, 15]
    lst3 = ["p", "q", "r", "s"]

    print("Various list operations")
    print("lst1[0]:", lst1[0])
    print("lst2[1:5]:", lst2[1:5])
    print("Value at index 2:", lst1[2])

    print("Insert/update an element")
    lst1[2] = 2001
    print("New value at index 2:", lst1[2])
    print("Modified lst1:", lst1)

    print("Delete index 2")
    del lst1[2]
    print("After deletion:", lst1)

    print("len(lst1):", len(lst1))
    # Python 3 does not order unrelated types such as str and int.
    # Use a homogeneous list when demonstrating max() and min().
    text_values = ["java", "cloud", "python"]
    print("max(text_values):", max(text_values))
    print("min(text_values):", min(text_values))

    print("sum(lst2):", sum(lst2))
    print("Average of lst2:", sum(lst2) / len(lst2))

    print("Delete a slice from lst1")
    del lst1[1:4]
    print("Modified lst1:", lst1)

    print("Remove an item from lst3")
    lst3.remove("p")
    print("lst3:", lst3)

    print("Sort lst2")
    lst2.sort()
    print(lst2)

    print("Append an item")
    lst2.append(18)
    print("lst2 after append:", lst2)

    print("Slice examples")
    print("lst2[1:5]:", lst2[1:5])
    print("lst3[2:]:", lst3[2:])

    print("Multiply each item in lst2 by 3")
    for index in range(len(lst2)):
        lst2[index] = lst2[index] * 3
    print(lst2)

    print("Create a list from a string")
    text = "python"
    characters = list(text)
    print(text)
    print(characters)

    sentence = "welcome to python programming"
    words = sentence.split()
    print(sentence)
    print(words)
    print("words[1:3]:", words[1:3])
    print("words[:2]:", words[:2])

    hyphenated = "python-program-is-easy"
    delimiter = "-"
    split_words = hyphenated.split(delimiter)
    print("Split using '-':", split_words)
    print("Join using '***':", "***".join(split_words))

    print("List comparison (Python 3 replacement for cmp)")
    print(compare_lists([1, 2], [1, 3]))
    print(compare_lists([1, 3], [1, 2]))
    print(compare_lists([1, 2], [1, 2]))

    lst4 = lst3 + [786]
    print("lst3:", lst3)
    print("lst4:", lst4)
    print("Compare lst3 and lst4:", compare_lists(lst3, lst4))

    numeric = [9, 18, 27, 36, 45]
    words_for_min_max = ["java", "cloud", "python"]
    print("Maximum numeric value:", max(numeric))
    print("Minimum numeric value:", min(numeric))
    print("Maximum word:", max(words_for_min_max))
    print("Minimum word:", min(words_for_min_max))

    lst5 = lst2.copy()
    print("Copied list:", lst5)
    print("pop() returns:", lst2.pop())
    if len(lst2) > 2:
        print("pop(2) returns:", lst2.pop(2))
    lst2.reverse()
    print("After reverse:", lst2)
    lst2.sort()
    print("After sort:", lst2)
    print("End of Chapter 5 list demonstration")

if __name__ == "__main__":
    main()
