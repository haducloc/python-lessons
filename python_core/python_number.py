# 1. Basic integers and floats
a = 10          # int
b = 3           # int
c = 3.5         # float (like double)
d = 123456789012345678901234567890  # very big int (like "long" in other languages)

print("a =", a, "type:", type(a))
print("b =", b, "type:", type(b))
print("c =", c, "type:", type(c))
print("d =", d, "type:", type(d))

# 2. Arithmetic operations
print("\n--- Arithmetic ---")
print("a + b =", a + b)
print("a - b =", a - b)
print("a * b =", a * b)
print("a / b =", a / b)        # float division
print("a // b =", a // b)      # integer division
print("a % b =", a % b)        # remainder
print("a ** b =", a ** b)      # exponent

# 3. Converting between types
print("\n--- Type conversion ---")
x = 5
y = 2.9
print("x =", x, "type:", type(x))
print("y =", y, "type:", type(y))

x_to_float = float(x)
y_to_int = int(y)  # truncates (cuts off decimals)

print("float(x) =", x_to_float, "type:", type(x_to_float))
print("int(y) =", y_to_int, "type:", type(y_to_int))

# 4. Simple user input with numbers
print("\n--- User input ---")
user_number_str = input("Enter a number: ")
user_number = float(user_number_str)  # try int() also

print("You entered:", user_number, "type:", type(user_number))
print("Number * 2 =", user_number * 2)

# 5. Small practice tasks (do them yourself!):
# - Change the code so it asks for two numbers and prints their:
#   sum, difference, product, quotient, and remainder.
# - Make the program calculate the area of a circle from a radius input.
# - Make it calculate Celsius -> Fahrenheit or Fahrenheit -> Celsius.
