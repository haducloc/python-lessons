# 1. Basic booleans
is_admin = True
is_logged_in = False

print("is_admin:", is_admin, "type:", type(is_admin))
print("is_logged_in:", is_logged_in, "type:", type(is_logged_in))

# 2. Comparisons produce booleans
a = 10
b = 20

print("\n--- Comparisons ---")
print("a == b:", a == b)
print("a != b:", a != b)
print("a < b:", a < b)
print("a > b:", a > b)
print("a <= b:", a <= b)
print("a >= b:", a >= b)

# 3. Logical operators (and, or, not)
print("\n--- Logical operators ---")
print("is_admin and is_logged_in:", is_admin and is_logged_in)
print("is_admin or is_logged_in:", is_admin or is_logged_in)
print("not is_logged_in:", not is_logged_in)

# 4. Combining input, numbers and booleans
print("\n--- User input with booleans ---")
age_str = input("Enter your age: ")
age = int(age_str)

is_adult = age >= 18
print("Is adult?", is_adult)

# 5. Practice tasks:
# - Ask the user for a number and print whether it is even or odd.
#   (Hint: number % 2 == 0)
# - Ask for a password and check if it equals a stored value (like "secret123").
# - Ask for two numbers and print True if the first is bigger than the second.
