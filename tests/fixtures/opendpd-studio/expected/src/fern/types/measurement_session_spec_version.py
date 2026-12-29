

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MeasurementSessionSpecVersion(enum.StrEnum):
    MEASUREMENT_SESSION_V1 = "measurement-session-v1"

    def visit(self, measurement_session_v1: typing.Callable[[], T_Result]) -> T_Result:
        if self is MeasurementSessionSpecVersion.MEASUREMENT_SESSION_V1:
            return measurement_session_v1()
