"""Chapter 5 Program 2 — Check whether a string is a palindrome (printed p. 134)."""

def is_palindrome(text):
    """Return True if text reads the same forwards and backwards."""
    return text == text[::-1]

def main():
    text = input("Enter a string: ")
    if is_palindrome(text):
        print("String is Palindrome")
    else:
        print("String is not a Palindrome")

if __name__ == "__main__":
    main()

# Python 3 adaptation: use text[::-1]. The old book's str(reversed(text))
# does not produce the reversed text in Python 3.
