

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementConfigSource(enum.StrEnum):
    MANUAL = "manual"
    MOCK_ADAPTER = "mock_adapter"

    def visit(self, manual: typing.Callable[[], T_Result], mock_adapter: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasurementConfigSource.MANUAL:
            return manual()
        if self is MeasurementConfigSource.MOCK_ADAPTER:
            return mock_adapter()
