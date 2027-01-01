"""5.1.5 Searching within Strings — Return the first matching index or -1."""
def find_character(text, target):
    """Return the first index of target in text; return -1 if not found."""
    index = 0
    while index < len(text):
        if text[index] == target:
            return index
        index += 1
    return -1

sample = "jack john"
print("Search 'j':", find_character(sample, "j"))
print("Search 'z':", find_character(sample, "z"))
