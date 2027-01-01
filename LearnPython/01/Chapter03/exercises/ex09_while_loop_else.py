"""
Chapter 3 — Exercise 9
Demonstrate a while loop with an else clause.
The else block runs when the loop finishes normally.
Run: python ex09_while_loop_else.py
"""

count = 0

while count < 3:
    print("Inside the while loop")
    print(count)
    count += 1  # Update count so the loop eventually stops.
else:
    print("Inside the else statement")
