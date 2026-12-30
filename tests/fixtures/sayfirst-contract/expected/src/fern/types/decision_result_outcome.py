

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionResultOutcome(enum.StrEnum):
    ALLOW = "allow"
    DENY = "deny"
    SUSPEND = "suspend"

    def visit(
        self,
        allow: typing.Callable[[], T_Result],
        deny: typing.Callable[[], T_Result],
        suspend: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DecisionResultOutcome.ALLOW:
            return allow()
        if self is DecisionResultOutcome.DENY:
            return deny()
        if self is DecisionResultOutcome.SUSPEND:
            return suspend()
