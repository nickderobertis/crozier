

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionDeltaType0(enum.StrEnum):
    SPOT = "spot"
    MBOX = "mbox"
    MLINE = "mline"
    MPOLYLINE = "mpolyline"
    REFTEMP = "reftemp"
    DIFF = "diff"

    def visit(
        self,
        spot: typing.Callable[[], T_Result],
        mbox: typing.Callable[[], T_Result],
        mline: typing.Callable[[], T_Result],
        mpolyline: typing.Callable[[], T_Result],
        reftemp: typing.Callable[[], T_Result],
        diff: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FunctionDeltaType0.SPOT:
            return spot()
        if self is FunctionDeltaType0.MBOX:
            return mbox()
        if self is FunctionDeltaType0.MLINE:
            return mline()
        if self is FunctionDeltaType0.MPOLYLINE:
            return mpolyline()
        if self is FunctionDeltaType0.REFTEMP:
            return reftemp()
        if self is FunctionDeltaType0.DIFF:
            return diff()
