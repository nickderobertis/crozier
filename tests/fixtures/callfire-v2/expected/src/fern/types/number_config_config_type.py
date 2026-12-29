

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberConfigConfigType(enum.StrEnum):
    """
    A type of config. Available values: TRACKING, IVR
    """

    IVR = "IVR"
    TRACKING = "TRACKING"

    def visit(self, ivr: typing.Callable[[], T_Result], tracking: typing.Callable[[], T_Result]) -> T_Result:
        if self is NumberConfigConfigType.IVR:
            return ivr()
        if self is NumberConfigConfigType.TRACKING:
            return tracking()
