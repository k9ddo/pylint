"""Binary operators passed as callbacks."""
# pylint: disable=missing-function-docstring


def callbacks(apply):
    apply(lambda x, y: x + y)  # [consider-using-operator]
    apply(lambda x, y: x - y)  # [consider-using-operator]
    apply(lambda x, y: y - x)
    apply(lambda x, y=1: x + y)
    apply(lambda x, y: x + y * 2)
