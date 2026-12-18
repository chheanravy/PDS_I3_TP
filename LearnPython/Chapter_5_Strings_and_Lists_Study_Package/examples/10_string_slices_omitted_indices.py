"""5.1.3 — Omitting slice boundaries uses the start or end of the string."""
text = "banana"
print("text[:4] =", text[:4])
print("text[2:] =", text[2:])
print("text[:] =", text[:])
# Important: text[4:0] is empty in Python because the default step is forward.
print("text[4:0] =", repr(text[4:0]))
print("text[4:6] =", text[4:6])
