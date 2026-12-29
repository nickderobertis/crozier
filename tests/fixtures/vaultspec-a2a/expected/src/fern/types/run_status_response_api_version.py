

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RunStatusResponseApiVersion(enum.StrEnum):
    V1 = "v1"

    def visit(self, v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is RunStatusResponseApiVersion.V1:
            return v1()
