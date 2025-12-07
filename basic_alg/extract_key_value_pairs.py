import re
s = "name=John;age=25;city=London"
pairs = dict(re.findall(r"(\w+)=([\w\s]+)", s))
print(pairs)
