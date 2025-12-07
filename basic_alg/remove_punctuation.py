import re
s = "Hello, world! Python is #1."
clean = re.sub(r"[^\w\s]", "", s)
print(clean)
