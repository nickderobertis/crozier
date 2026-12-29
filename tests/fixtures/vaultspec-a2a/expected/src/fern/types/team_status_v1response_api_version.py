

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TeamStatusV1ResponseApiVersion(enum.StrEnum):
    V1 = "v1"

    def visit(self, v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is TeamStatusV1ResponseApiVersion.V1:
            return v1()
