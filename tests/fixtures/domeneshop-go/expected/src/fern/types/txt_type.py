

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TxtType(enum.StrEnum):
    TXT = "TXT"

    def visit(self, txt: typing.Callable[[], T_Result]) -> T_Result:
        if self is TxtType.TXT:
            return txt()
