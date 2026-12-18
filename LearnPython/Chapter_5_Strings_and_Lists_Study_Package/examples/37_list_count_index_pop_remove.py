"""5.2.6 Built-in List Methods — count(), index(), pop() and remove()."""
values = ["hey", 234, 1.32, "book", 234, 100, 234]
print("Count of 234:", values.count(234))
print("Index of 100:", values.index(100))
removed_last = values.pop()
print("Popped last item:", removed_last)
values.remove("hey")
print("After remove('hey'):", values)
