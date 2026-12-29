

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SrvType(enum.StrEnum):
    SRV = "SRV"

    def visit(self, srv: typing.Callable[[], T_Result]) -> T_Result:
        if self is SrvType.SRV:
            return srv()
