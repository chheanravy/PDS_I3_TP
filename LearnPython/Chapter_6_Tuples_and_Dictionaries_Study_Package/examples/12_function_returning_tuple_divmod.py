"""6.1.5 Tuples as Return Values — Return quotient and remainder together."""
def div_mod(a, b):
    if b == 0:
        raise ZeroDivisionError("The divisor must not be zero.")
    quotient = a // b
    remainder = a % b
    return quotient, remainder

result = div_mod(10, 3)
print("Returned tuple:", result)
print("Type:", type(result).__name__)

quotient, remainder = div_mod(10, 3)
print("Quotient:", quotient)
print("Remainder:", remainder)
