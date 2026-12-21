from typing import Self


class Counter:
    def increment(self) -> Self:
        self.count += 1
        return self
