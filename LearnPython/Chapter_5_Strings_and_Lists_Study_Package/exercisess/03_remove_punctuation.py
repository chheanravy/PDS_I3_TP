"""Chapter 5 Program 3 — Remove punctuation from a string (printed p. 134)."""
import string

def remove_punctuation(text):
    """Return text with ASCII punctuation characters removed."""
    punctuation = string.punctuation
    result = ""
    for character in text:
        if character not in punctuation:
            result += character
    return result

def main():
    text = input("Enter a string: ")
    print(remove_punctuation(text))

if __name__ == "__main__":
    main()

# Example: ~~(#)[Hey!: how}^ are#*$ y*@o#u -> Hey how are you
