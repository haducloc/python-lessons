def common_elements(a, b):
    return list(set(a) & set(b))

if __name__ == "__main__":
    print(common_elements([1, 2, 3, 4], [3, 4, 5, 6]))
