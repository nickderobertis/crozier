

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetPolicyElementsRequestElementType(enum.StrEnum):
    CONDITION = "condition"
    ACTION = "action"

    def visit(self, condition: typing.Callable[[], T_Result], action: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetPolicyElementsRequestElementType.CONDITION:
            return condition()
        if self is GetPolicyElementsRequestElementType.ACTION:
            return action()
