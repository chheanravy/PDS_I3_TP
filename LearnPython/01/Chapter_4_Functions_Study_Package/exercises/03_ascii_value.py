"""Chapter 4 — Program 3: Find the ASCII value of a character (textbook p. 104)."""

def ascii_val_of(character):
    """Print the code value of exactly one character."""
    if len(character) != 1:
        raise ValueError("Please enter exactly one character.")
    value = ord(character)
    print("The ASCII/code value of", repr(character), "is", value)
    if value > 127:
        print("Note: this character is outside the basic ASCII range.")

def main():
    character = input("Enter one character: ")
    ascii_val_of(character)

if __name__ == "__main__":
    main()

# Textbook test cases: 'A' -> 65; space -> 32.
