

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction(enum.StrEnum):
    START_SEGMENT_ACTION = "start_segment_action"

    def visit(self, start_segment_action: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesMapSegmentationCapabilityRequestAction.START_SEGMENT_ACTION:
            return start_segment_action()
