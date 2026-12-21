"""Check recognizable docstring styles only."""


def show(value):  # [unexpected-docstring-style]
    """Show a value.

    :param int value: Number to show.
    """
    print(value)


def display(value):
    """Display a value.

    Args:
        value (int): Number to show.
    """
    print(value)


def render(value):  # [unexpected-docstring-style]
    """Render a value.

    Parameters
    ----------
    value : int
        Number to render.
    """
    print(value)


def simple():
    """No style-specific sections."""
