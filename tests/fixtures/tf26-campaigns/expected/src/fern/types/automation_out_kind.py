

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationOutKind(enum.StrEnum):
    SCHEDULED_REPORT = "scheduled_report"
    CONDITION_ALERT = "condition_alert"

    def visit(
        self, scheduled_report: typing.Callable[[], T_Result], condition_alert: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AutomationOutKind.SCHEDULED_REPORT:
            return scheduled_report()
        if self is AutomationOutKind.CONDITION_ALERT:
            return condition_alert()
