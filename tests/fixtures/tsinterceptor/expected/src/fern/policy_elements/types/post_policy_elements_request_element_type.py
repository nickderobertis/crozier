

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PostPolicyElementsRequestElementType(enum.StrEnum):
    FILTER = "filter"
    ACTION = "action"

    def visit(self, filter: typing.Callable[[], T_Result], action: typing.Callable[[], T_Result]) -> T_Result:
        if self is PostPolicyElementsRequestElementType.FILTER:
            return filter()
        if self is PostPolicyElementsRequestElementType.ACTION:
            return action()
