

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AutomationInKind(enum.StrEnum):
    SCHEDULED_REPORT = "scheduled_report"
    CONDITION_ALERT = "condition_alert"

    def visit(
        self, scheduled_report: typing.Callable[[], T_Result], condition_alert: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AutomationInKind.SCHEDULED_REPORT:
            return scheduled_report()
        if self is AutomationInKind.CONDITION_ALERT:
            return condition_alert()
