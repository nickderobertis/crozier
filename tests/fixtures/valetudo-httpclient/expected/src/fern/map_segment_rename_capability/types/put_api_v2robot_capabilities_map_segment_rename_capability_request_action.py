

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction(enum.StrEnum):
    RENAME_SEGMENT = "rename_segment"

    def visit(self, rename_segment: typing.Callable[[], T_Result]) -> T_Result:
        if self is PutApiV2RobotCapabilitiesMapSegmentRenameCapabilityRequestAction.RENAME_SEGMENT:
            return rename_segment()
