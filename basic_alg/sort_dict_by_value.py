def sort_dict_by_value(d: dict):
    return dict(sorted(d.items(), key=lambda x: x[1]))

if __name__ == "__main__":
    print(sort_dict_by_value({"apple": 3, "banana": 5, "cherry": 2}))
