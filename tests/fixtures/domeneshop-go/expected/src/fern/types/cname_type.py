

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CnameType(enum.StrEnum):
    CNAME = "CNAME"

    def visit(self, cname: typing.Callable[[], T_Result]) -> T_Result:
        if self is CnameType.CNAME:
            return cname()
