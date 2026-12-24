"""Chapter 6 Program 6 — Demonstrate tuple functions and operations (printed pp. 169–171).

Python 3 adaptation of the textbook program:
- print() syntax is modernized.
- cmp() is replaced with compare_tuples().
- zip() is not needed in this demonstration.
- Deleting a tuple variable is demonstrated safely with a NameError check.
"""

def compare_tuples(left, right):
    """Return -1, 0 or 1 as a Python 3 replacement for the old cmp()."""
    if left < right:
        return -1
    if left > right:
        return 1
    return 0

def main():
    tpl = ()
    print("tpl is empty:", tpl)

    tpl1 = (1, 2, 3, 5, 7, 11)
    tpl2 = ("aaa", "pqr", "uvw", "zzz")
    print("Displaying tuple 1:", tpl1)
    print("Displaying tuple 2:", tpl2)

    tpl3 = tpl1 + tpl2
    print("Concatenated tuple:", tpl3)

    print("Lengths:", len(tpl1), len(tpl2))
    print("Maximum values:", max(tpl1), max(tpl2))
    print("Minimum values:", min(tpl1), min(tpl2))

    print("Membership:")
    if "uvw" in tpl3:
        print("uvw found")
    if "9" not in tpl2:
        print("9 not found")

    print("Slicing:")
    print("tpl3[1:]:", tpl3[1:])
    print("tpl2[:1]:", tpl2[:1])
    print("tpl3[3:9]:", tpl3[3:9])

    tpl4 = ("aaa", "sss", "www", "python", "program")
    index = tpl4.index("python")
    print("Index and value:", index, tpl4[index])

    print("Count of 1 in tpl2:", tpl2.count("1"))
    print("Count of 3 in tpl3:", tpl3.count(3))
    print("Count of 30 in tpl3:", tpl3.count(30))

    print("Tuple comparisons:")
    print(compare_tuples(tpl1, tpl2))
    print(compare_tuples(tpl2, tpl1))
    print(compare_tuples(tpl1, tpl3))
    print(compare_tuples(tpl3, tpl2))

    converted = tuple(tpl3)
    print("Converted tuple:", converted)

    print("Deleting a tuple variable:")
    del tpl3
    try:
        print(tpl3)
    except NameError as error:
        print("Expected NameError after del:", error)

if __name__ == "__main__":
    main()
