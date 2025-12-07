import re
s = "hello cat, where is the cat?"
replacements = {"cat": "dog", "hello": "hi"}
pattern = re.compile("|".join(map(re.escape, replacements.keys())))
result = pattern.sub(lambda m: replacements[m.group(0)], s)
print(result)
