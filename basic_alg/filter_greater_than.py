def filter_greater_than(nums, threshold):
    return [n for n in nums if n > threshold]

if __name__ == "__main__":
    print(filter_greater_than([5, 12, 7, 18, 3, 25], 10))
