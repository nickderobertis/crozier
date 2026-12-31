

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ChatMessagePolicyViolationVerdictDetailsTypes(enum.StrEnum):
    NONE = "none"
    ALLOW_FALSE_POSITIVE_OVERRIDE = "allowFalsePositiveOverride"
    ALLOW_OVERRIDE_WITHOUT_JUSTIFICATION = "allowOverrideWithoutJustification"
    ALLOW_OVERRIDE_WITH_JUSTIFICATION = "allowOverrideWithJustification"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        allow_false_positive_override: typing.Callable[[], T_Result],
        allow_override_without_justification: typing.Callable[[], T_Result],
        allow_override_with_justification: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ChatMessagePolicyViolationVerdictDetailsTypes.NONE:
            return none()
        if self is ChatMessagePolicyViolationVerdictDetailsTypes.ALLOW_FALSE_POSITIVE_OVERRIDE:
            return allow_false_positive_override()
        if self is ChatMessagePolicyViolationVerdictDetailsTypes.ALLOW_OVERRIDE_WITHOUT_JUSTIFICATION:
            return allow_override_without_justification()
        if self is ChatMessagePolicyViolationVerdictDetailsTypes.ALLOW_OVERRIDE_WITH_JUSTIFICATION:
            return allow_override_with_justification()
