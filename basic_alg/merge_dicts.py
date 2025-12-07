def merge_dicts(d1, d2):
    return {**d1, **d2}

if __name__ == "__main__":
    print(merge_dicts({"a": 1, "b": 2}, {"b": 3, "c": 4}))
# Output: {'a': 1, 'b': 3, 'c': 4}