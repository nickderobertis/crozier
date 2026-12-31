

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleOperatorsWildcard(enum.StrEnum):
    """
    If used then this property should appear as the only child property
    * "*" - All users are allowed
    """

    ALL = "*"

    def visit(self, all_: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRuleOperatorsWildcard.ALL:
            return all_()
