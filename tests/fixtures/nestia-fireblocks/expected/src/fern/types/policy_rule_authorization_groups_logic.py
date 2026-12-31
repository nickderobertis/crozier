

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PolicyRuleAuthorizationGroupsLogic(enum.StrEnum):
    """
    * AND - requires approval of all authorization groups
    * OR - requires approval of at least one of the authorization groups
    """

    AND = "AND"
    OR = "OR"

    def visit(self, and_: typing.Callable[[], T_Result], or_: typing.Callable[[], T_Result]) -> T_Result:
        if self is PolicyRuleAuthorizationGroupsLogic.AND:
            return and_()
        if self is PolicyRuleAuthorizationGroupsLogic.OR:
            return or_()
