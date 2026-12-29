

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRulesItemType(enum.StrEnum):
    ALLOW = "allow"
    DENY = "deny"

    def visit(self, allow: typing.Callable[[], T_Result], deny: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRulesItemType.ALLOW:
            return allow()
        if self is PolicyRulesItemType.DENY:
            return deny()
