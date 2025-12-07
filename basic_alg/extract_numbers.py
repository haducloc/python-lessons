import re
s = "Order ID: 56789, Amount: $123.45"
nums = re.findall(r"\d+\.?\d*", s)
print(nums)
