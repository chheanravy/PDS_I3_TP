"""
Chapter 3, Section 3.13.1 — for ... else and range()
Book page 66

The else block runs when the for loop finishes normally.
range(7) generates integers from 0 through 6.
"""

for number in range(7):
    print(number)
else:
    # This runs because the loop completed without break.
    print("Else Part")

# If break stops the loop early, the loop's else block is skipped.
for number in range(5):
    if number == 2:
        break
    print("Before break:", number)
else:
    print("This message will not be displayed.")
