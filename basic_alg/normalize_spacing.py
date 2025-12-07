import re
s = "   Python   is    great!   "
normalized = re.sub(r"\s+", " ", s.strip())
print(normalized)
