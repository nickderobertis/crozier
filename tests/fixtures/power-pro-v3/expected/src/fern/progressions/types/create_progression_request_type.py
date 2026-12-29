

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateProgressionRequestType(enum.StrEnum):
    LINEAR = "LINEAR"
    CYCLE = "CYCLE"

    def visit(self, linear: typing.Callable[[], T_Result], cycle: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateProgressionRequestType.LINEAR:
            return linear()
        if self is CreateProgressionRequestType.CYCLE:
            return cycle()
