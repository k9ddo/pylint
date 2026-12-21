"""Report parameters typed in both places."""


def greet(name: str):  # [redundant-param-type-doc]
    """Greet someone.

    Args:
        name (str): Person to greet.
    """
    print(name)


def welcome(name: str):
    """Greet someone.

    Args:
        name: Person to greet.
    """
    print(name)


def display(zeta: int, other, *, alpha: str):  # [redundant-param-type-doc]
    """Display values.

    :param int zeta: First.
    :param str other: Second.
    :param str alpha: Last.
    """
    print(zeta, other, alpha)
