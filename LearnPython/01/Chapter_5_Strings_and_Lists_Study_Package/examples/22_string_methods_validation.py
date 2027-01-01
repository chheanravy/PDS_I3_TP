"""5.1.8 String Methods — Test the contents of strings."""
tests = [
    ("Python3", "isalnum"),
    ("Python", "isalpha"),
    ("12345", "isdigit"),
    ("python", "islower"),
    ("   ", "isspace"),
    ("Hello World", "istitle"),
    ("PYTHON", "isupper"),
    ("123", "isdecimal"),
]
for value, method_name in tests:
    result = getattr(value, method_name)()
    print(f"{value!r}.{method_name}() -> {result}")
