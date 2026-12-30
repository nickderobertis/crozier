

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasureFunctionAlarmMeasureFuncType(enum.StrEnum):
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
        if self is MeasureFunctionAlarmMeasureFuncType.SPOT:
            return spot()
        if self is MeasureFunctionAlarmMeasureFuncType.MBOX:
            return mbox()
        if self is MeasureFunctionAlarmMeasureFuncType.MLINE:
            return mline()
        if self is MeasureFunctionAlarmMeasureFuncType.MPOLYLINE:
            return mpolyline()
        if self is MeasureFunctionAlarmMeasureFuncType.REFTEMP:
            return reftemp()
        if self is MeasureFunctionAlarmMeasureFuncType.DIFF:
            return diff()
