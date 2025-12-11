# In Python, there is no separate 'char' type.
# A character is just a string of length 1.

# 1. Basic strings
first_name = "Loc"
last_name = "Ha"
full_name = first_name + " " + last_name

print("First name:", first_name)
print("Last name:", last_name)
print("Full name:", full_name)
print("Type of full_name:", type(full_name))

# 2. Indexing and slicing (working with characters)
word = "Nebraska"
print("\nWord:", word)
print("First character:", word[0])     # 'N'
print("Second character:", word[1])    # 'e'
print("Last character:", word[-1])     # 'a'
print("First 3 characters:", word[:3]) # 'Neb'
print("Middle part:", word[2:6])       # 'bras'

# 3. String methods
print("\n--- String methods ---")
text = "  hello world from python  "
print("Original:", repr(text))
print("Upper:", text.upper())
print("Lower:", text.lower())
print("Stripped:", repr(text.strip()))
print("Replace 'world' with 'Loc':", text.replace("world", "Loc"))
print("Length of text:", len(text))

# 4. Checking contents
print("\n--- Checking contents ---")
email = "user@example.com"
print("email contains '@' ?", "@" in email)
print("Does 'Neb' appear in 'Nebraska'?", "Neb" in word)

# 5. String formatting (f-strings)
age = 30
message = f"My name is {full_name} and I am {age} years old."
print("\nFormatted message:", message)

# 6. User input with strings
print("\n--- User input ---")
user_text = input("Type a sentence: ")
print("You typed:", user_text)
print("It has", len(user_text), "characters.")
print("Uppercase:", user_text.upper())

# 7. Practice ideas:
# - Ask the user for their first name and last name, then print initials.
# - Ask the user for a sentence, count how many times 'a' appears.
# - Ask for a word and print it reversed (hint: word[::-1]).
