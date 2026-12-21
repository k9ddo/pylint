# Licensed under the GPL: https://www.gnu.org/licenses/old-licenses/gpl-2.0.html
# For details: https://github.com/pylint-dev/pylint/blob/main/LICENSE
# Copyright (c) https://github.com/pylint-dev/pylint/blob/main/CONTRIBUTORS.txt

from __future__ import annotations

import tokenize
from typing import TYPE_CHECKING

from pylint.checkers import BaseTokenChecker
from pylint.interfaces import HIGH

if TYPE_CHECKING:
    from pylint.lint import PyLinter


class FloatLiteralChecker(BaseTokenChecker):
    name = "float-literal"
    msgs = {
        "C3801": (
            "Write digits on both sides of the decimal point",
            "incomplete-float-literal",
            "Used when a literal lacks a digit on either side of the decimal point.",
        ),
    }

    def process_tokens(self, tokens: list[tokenize.TokenInfo]) -> None:
        for token in tokens:
            if token.type != tokenize.NUMBER or "." not in token.string:
                continue
            mantissa = token.string.lower().removesuffix("j").partition("e")[0]
            if mantissa.startswith(".") or mantissa.endswith("."):
                self.add_message(
                    "incomplete-float-literal",
                    line=token.start[0],
                    col_offset=token.start[1],
                    confidence=HIGH,
                )


def register(linter: PyLinter) -> None:
    linter.register_checker(FloatLiteralChecker(linter))
