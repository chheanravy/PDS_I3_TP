"""Chapter 5 Program 1 — Find duplicate characters in a string (printed p. 134)."""

def duplicate_characters(text):
    """Return duplicate characters once each, in order of first repeated discovery."""
    seen = set()
    duplicates = []
    duplicate_seen = set()

    for character in text:
        if character in seen and character not in duplicate_seen:
            duplicates.append(character)
            duplicate_seen.add(character)
        else:
            seen.add(character)
    return duplicates

def main():
    text = input("Enter a string: ")
    duplicates = duplicate_characters(text)
    if duplicates:
        print("Duplicate characters:", "".join(duplicates))
    else:
        print("No duplicate characters found.")

if __name__ == "__main__":
    main()

# Textbook sample: "java" -> "a".
