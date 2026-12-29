

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DriveFollowUpRestrictType(enum.StrEnum):
    UNSPECIFIED = "UNSPECIFIED"
    FOLLOWUP_SUGGESTIONS = "FOLLOWUP_SUGGESTIONS"
    FOLLOWUP_ACTION_ITEMS = "FOLLOWUP_ACTION_ITEMS"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        followup_suggestions: typing.Callable[[], T_Result],
        followup_action_items: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DriveFollowUpRestrictType.UNSPECIFIED:
            return unspecified()
        if self is DriveFollowUpRestrictType.FOLLOWUP_SUGGESTIONS:
            return followup_suggestions()
        if self is DriveFollowUpRestrictType.FOLLOWUP_ACTION_ITEMS:
            return followup_action_items()
