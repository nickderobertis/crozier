

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchParseJobConfigType(enum.StrEnum):
    PARSE = "parse"

    def visit(self, parse: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchParseJobConfigType.PARSE:
            return parse()
