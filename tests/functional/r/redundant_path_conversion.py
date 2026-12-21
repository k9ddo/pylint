"""Paths work directly with the built-in open function."""
# pylint: disable=invalid-name,missing-function-docstring
from pathlib import Path

path = Path("data.txt")
with open(str(path), encoding="utf-8") as stream:  # [redundant-path-conversion]
    print(stream.read())

with open(file=str(Path("data.txt")), encoding="utf-8") as other:  # [redundant-path-conversion]
    print(other.read())


def read(value):
    with open(str(value), encoding="utf-8") as handle:
        return handle.read()


with open(path, encoding="utf-8") as direct:
    print(direct.read())
