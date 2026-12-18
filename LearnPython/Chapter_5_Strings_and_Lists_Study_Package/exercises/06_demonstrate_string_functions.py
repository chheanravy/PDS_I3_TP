"""Chapter 5 Program 6 — Demonstrate string functions and operations (pp. 135–137)."""

def main():
    text1 = "python program"
    text2 = "string operations"

    print("Display single quotation marks: ' '")
    print("Lengths:")
    print(len(text1))
    print(len(text2))

    print("First occurrences:")
    print(text1.index("o"))
    print(text2.index("r"))

    print("Number of occurrences:")
    print(text1.count("o"))
    print(text2.count("i"))

    print("text1 slice operations:")
    print(text1[2:9])
    print(text1[2:9:2])
    print(text1[2:7])
    print(text1[2:9:1])
    print(text1[::-1])

    print("text2 slice operations:")
    print(text2[1:6])
    print(text2[2:8:2])
    print(text2[2:8])
    print(text2[2:8:1])
    print(text2[::-1])

    print("Upper case:")
    print(text1.upper())
    print(text2.upper())

    print("Lower case:")
    print(text1.lower())
    print(text2.lower())

    print("Starts with:")
    print(text1.startswith("python"))
    print(text2.startswith("Hello"))

    print("Ends with:")
    print(text1.endswith("asdfasdfasdf"))
    print(text2.endswith("operations"))

    print("Split operations:")
    words1 = text1.split(" ")
    words2 = text2.split(" ")
    print(words1)
    print(words2)

    print("String concatenation:")
    print(text1 + text2)

if __name__ == "__main__":
    main()
