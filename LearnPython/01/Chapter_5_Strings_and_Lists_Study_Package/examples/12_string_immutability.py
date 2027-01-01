"""5.1.4 Strings are Immutable — Existing string characters cannot be assigned."""
text = "hello python"
print("Original:", text)
try:
    text[0] = "p"
except TypeError as error:
    print("Expected TypeError:", error)
