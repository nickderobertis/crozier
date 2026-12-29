

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class UpdateProgressionRequestType(enum.StrEnum):
    LINEAR = "LINEAR"
    CYCLE = "CYCLE"

    def visit(self, linear: typing.Callable[[], T_Result], cycle: typing.Callable[[], T_Result]) -> T_Result:
        if self is UpdateProgressionRequestType.LINEAR:
            return linear()
        if self is UpdateProgressionRequestType.CYCLE:
            return cycle()
