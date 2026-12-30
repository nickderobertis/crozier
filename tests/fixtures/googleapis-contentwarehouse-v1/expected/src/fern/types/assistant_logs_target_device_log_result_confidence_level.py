

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantLogsTargetDeviceLogResultConfidenceLevel(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    LOW_CONFIDENCE = "LOW_CONFIDENCE"
    HIGH_CONFIDENCE = "HIGH_CONFIDENCE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        low_confidence: typing.Callable[[], T_Result],
        high_confidence: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantLogsTargetDeviceLogResultConfidenceLevel.UNKNOWN:
            return unknown()
        if self is AssistantLogsTargetDeviceLogResultConfidenceLevel.LOW_CONFIDENCE:
            return low_confidence()
        if self is AssistantLogsTargetDeviceLogResultConfidenceLevel.HIGH_CONFIDENCE:
            return high_confidence()
