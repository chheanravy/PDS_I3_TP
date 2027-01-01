"""5.2.6 — Python 3 alternative to the old Python 2 cmp() function."""
def compare_lists(left, right):
    """Return -1, 0 or 1 using lexicographic comparison."""
    if left < right:
        return -1
    if left > right:
        return 1
    return 0

print(compare_lists([1, 2], [1, 3]))  # -1
print(compare_lists([1, 3], [1, 2]))  # 1
print(compare_lists([1, 2], [1, 2]))  # 0

# Python 3 has no built-in cmp(); lists being compared should have comparable items.
