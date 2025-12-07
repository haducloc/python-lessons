import json

def parse_json(json_str: str):
    return json.loads(json_str)

if __name__ == "__main__":
    data = parse_json('{"name":"Tom","age":25,"city":"London"}')

    print(data)
    print(data["name"], data["city"])
