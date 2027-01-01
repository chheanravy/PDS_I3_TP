"""Chapter 4 — Program 7: Demonstrate built-in functions (pp. 106–108)."""
import math
from datetime import date

def demonstrate_conversion():
    """Convert an integer to binary, octal and hexadecimal."""
    number = int(input("Enter the value of an integer: "))
    print("The decimal value of", number, "is:")
    print(bin(number), "in binary")
    print(oct(number), "in octal")
    print(hex(number), "in hexadecimal")

def integer_to_float():
    """Convert an integer to a floating-point number."""
    number = int(input("Enter the value of an integer: "))
    print("Float value is", float(number))

def mathematical_functions():
    """Demonstrate floor, round, ceil, abs and sqrt."""
    number = float(input("Enter a decimal number: "))
    print("Floor value is:", math.floor(number))
    print("Round value is:", round(number))
    print("Ceiling value is:", math.ceil(number))

    integer = int(input("Enter a non-negative integer: "))
    if integer < 0:
        print("Square root requires a non-negative integer.")
        return
    print("Absolute value is", abs(integer))
    print("Square root is", math.sqrt(integer))

def date_and_time():
    """Display today's date and selected date fields."""
    today = date.today()
    print(today)
    print("ctime:", today.ctime())
    print("tuple:", today.timetuple())
    print("ordinal:", today.toordinal())
    print("Year:", today.year)
    print("Month:", today.month)
    print("Day:", today.day)

def main():
    while True:
        print("\\nWelcome to Chapter 4 built-in functions")
        print("Your options are:")
        print("1) Demonstrate conversion")
        print("2) Integer to float conversion")
        print("3) Mathematical functions")
        print("4) Date and time")
        print("5) Quit")
        choice = input("Enter the option (1-5): ").strip()

        if choice == "1":
            demonstrate_conversion()
        elif choice == "2":
            integer_to_float()
        elif choice == "3":
            mathematical_functions()
        elif choice == "4":
            date_and_time()
        elif choice == "5":
            print("Thank you for using the program!")
            break
        else:
            print("Invalid option. Please enter a number from 1 to 5.")

if __name__ == "__main__":
    main()
