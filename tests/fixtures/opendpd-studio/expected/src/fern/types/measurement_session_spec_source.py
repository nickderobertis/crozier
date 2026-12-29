

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementSessionSpecSource(enum.StrEnum):
    MEASURED = "measured"
    MOCK = "mock"

    def visit(self, measured: typing.Callable[[], T_Result], mock: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasurementSessionSpecSource.MEASURED:
            return measured()
        if self is MeasurementSessionSpecSource.MOCK:
            return mock()
