

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatMessagePolicyViolationUserActionTypes(enum.StrEnum):
    NONE = "none"
    OVERRIDE = "override"
    REPORT_FALSE_POSITIVE = "reportFalsePositive"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        override: typing.Callable[[], T_Result],
        report_false_positive: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChatMessagePolicyViolationUserActionTypes.NONE:
            return none()
        if self is ChatMessagePolicyViolationUserActionTypes.OVERRIDE:
            return override()
        if self is ChatMessagePolicyViolationUserActionTypes.REPORT_FALSE_POSITIVE:
            return report_false_positive()
