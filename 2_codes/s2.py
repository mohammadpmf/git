from json import load


def read_file():
    with open("2_codes/alaki.txt", "r") as f:
        return f.read()


def read_json():
    with open("2_codes/data.json", "r") as f:
        return load(f)


print("Hello")
print(read_file())
print(read_json())