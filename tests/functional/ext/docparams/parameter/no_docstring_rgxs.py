"""Additional docstring exemptions preserve the default private-name pattern."""
# pylint: disable=too-few-public-methods,unused-argument


class GeneratedModel:
    def forward(self):
        pass


def _private():
    pass


def forward(value):
    """A documented function with an undocumented parameter."""


def forward_extra():  # [missing-function-docstring]
    pass
