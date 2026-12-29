

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RuleAction(enum.StrEnum):
    """
    The action set on the rule.
    """

    ALLOW = "allow"
    BLOCK = "block"

    def visit(self, allow: typing.Callable[[], T_Result], block: typing.Callable[[], T_Result]) -> T_Result:
        if self is RuleAction.ALLOW:
            return allow()
        if self is RuleAction.BLOCK:
            return block()
