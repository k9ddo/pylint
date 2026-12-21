class Counter:
    def increment(self) -> "Counter":  # [consider-using-self]
        self.count += 1
        return self
