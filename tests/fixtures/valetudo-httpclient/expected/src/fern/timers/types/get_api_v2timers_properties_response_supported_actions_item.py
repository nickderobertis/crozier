

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetApiV2TimersPropertiesResponseSupportedActionsItem(enum.StrEnum):
    FULL_CLEANUP = "full_cleanup"
    SEGMENT_CLEANUP = "segment_cleanup"

    def visit(
        self, full_cleanup: typing.Callable[[], T_Result], segment_cleanup: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is GetApiV2TimersPropertiesResponseSupportedActionsItem.FULL_CLEANUP:
            return full_cleanup()
        if self is GetApiV2TimersPropertiesResponseSupportedActionsItem.SEGMENT_CLEANUP:
            return segment_cleanup()
