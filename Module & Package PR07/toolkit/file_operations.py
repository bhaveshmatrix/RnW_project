from pathlib import Path


def create_file(file_name):
    path = Path(file_name)
    path.touch(exist_ok=False)


def write_file(file_name, data):
    with open(file_name, "w", encoding="utf-8") as file:
        file.write(data)


def read_file(file_name):
    with open(file_name, "r", encoding="utf-8") as file:
        return file.read()


def append_file(file_name, data):
    with open(file_name, "a", encoding="utf-8") as file:
        file.write(data + "\n")
