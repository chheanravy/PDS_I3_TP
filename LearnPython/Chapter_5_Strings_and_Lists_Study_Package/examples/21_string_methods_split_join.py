"""5.1.8 String Methods — split(), splitlines() and join()."""
sentence = "Welcome to Python programming"
words = sentence.split()
print("Words:", words)
print("Join with hyphens:", "-".join(words))
two_lines = "First line\\nSecond line"
print("Split lines:", two_lines.splitlines())
limited = "John is a good student"
print("Split at most twice:", limited.split(" ", 2))
