import re
s = "1234567890"
formatted = re.sub(r"(\d{3})(\d{3})(\d{4})", r"(\1) \2-\3", s)
print(formatted)
