"""5.2.3 — Use range(len(list)) to update elements."""
values = [10, 20, 30, 40]
for index in range(len(values)):
    values[index] = values[index] + 4
print(values)  # [14, 24, 34, 44]
