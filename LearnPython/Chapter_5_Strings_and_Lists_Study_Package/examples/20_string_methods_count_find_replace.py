"""5.1.8 String Methods — count(), find(), index() and replace()."""
text = "This is my first Python program. My first Python program is simple."
print("Count of 'first':", text.count("first"))
print("First index of 'Python':", text.find("Python"))
print("Index of 'program':", text.index("program"))
print("Replace all:", text.replace("first", "second"))
print("Replace first occurrence only:", text.replace("first", "second", 1))
print("Missing with find():", text.find("not-here"))  # -1
