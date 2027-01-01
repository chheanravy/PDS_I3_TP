"""5.1.7 String Formatting Operator — Use %s, %d, %c, %o, %x and %f."""
name = "John"
age = 26
print("My name is %s and age is %d years." % (name, age))
print("The first letter of %s is %c" % ("python", "p"))
print("%o is the octal equivalent of %d" % (9, 9))
print("%x is the hexadecimal equivalent of %d" % (12, 12))
print("%X is the hexadecimal equivalent of %d" % (12, 12))
print("%.2f is a floating-point number" % 8.98354)
print("%e is exponential notation" % 8.98354)
