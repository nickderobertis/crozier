

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MediationInfoType(enum.StrEnum):
    IN = "in"
    OUT = "out"
    FAULT = "fault"

    def visit(
        self,
        in_: typing.Callable[[], T_Result],
        out: typing.Callable[[], T_Result],
        fault: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MediationInfoType.IN:
            return in_()
        if self is MediationInfoType.OUT:
            return out()
        if self is MediationInfoType.FAULT:
            return fault()
