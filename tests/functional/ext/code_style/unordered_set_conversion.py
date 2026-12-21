"""Only flag conversions from sets with no explicit ordering."""
# pylint: disable=redefined-builtin

VALUES = {"a", "b"}
FIRST = list(VALUES)  # [unordered-set-conversion]
SECOND = tuple({1, 3})  # [unordered-set-conversion]
STABLE = sorted(list(VALUES))
ORDERED = tuple(sorted(VALUES))
SEQUENCE = list((1, 2))


def convert(list):
    """A user-defined callable need not be a sequence constructor."""
    return list(VALUES)


def custom(sorted):
    """A shadowed sorted function need not sort."""
    return sorted(tuple(VALUES))  # [unordered-set-conversion]


def deduplicate(values):
    """A set constructed from an unknown iterable is still a set."""
    unique = set(values)
    return list(unique)  # [unordered-set-conversion]
