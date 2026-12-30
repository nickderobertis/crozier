

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateState(enum.StrEnum):
    OPTED_IN = "OPTED_IN"
    OPTED_OUT = "OPTED_OUT"

    def visit(self, opted_in: typing.Callable[[], T_Result], opted_out: typing.Callable[[], T_Result]) -> T_Result:
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateState.OPTED_IN:
            return opted_in()
        if self is AssistantApiNotificationOutputRestrictionsOptOutStateCategoryStateState.OPTED_OUT:
            return opted_out()
