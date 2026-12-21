"""Only fluent methods returning the original instance qualify."""
from __future__ import annotations

# pylint: disable=missing-function-docstring,missing-class-docstring


class Counter:
    def increment(self) -> Counter:  # [consider-using-self]
        return self

    def reset(self) -> "Counter":  # [consider-using-self]
        def nested():
            return Counter()
        nested()
        return self

    def copy(self) -> Counter:
        return Counter()

    def maybe(self, flag) -> Counter:
        if flag:
            return self
        return Counter()

    @staticmethod
    def identity(value) -> Counter:
        return value
