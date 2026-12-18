"""5.1.8 String Methods — Strip whitespace and test prefixes or suffixes."""
text = "   Welcome to Python   "
print("Original:", repr(text))
print("strip:", repr(text.strip()))
print("lstrip:", repr(text.lstrip()))
print("rstrip:", repr(text.rstrip()))

phrase = "Welcome to programming in python"
print("startswith Welcome:", phrase.startswith("Welcome"))
print("endswith python:", phrase.endswith("python"))
print("endswith in in selected range:", phrase.endswith("in", 0, 31))
