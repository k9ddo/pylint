"""Names marked as intentionally unused should not be read."""
# pylint: disable=missing-function-docstring


def show():
    unused_value = 3
    print(unused_value)  # [used-dummy-variable]


def unpack(entries):
    for name, ignored_entry in entries:
        print(name, ignored_entry)  # [used-dummy-variable]


def untouched():
    unused_value = 3
    _private = 4
    return _private
