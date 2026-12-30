

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetWorkflowsRequestOwnerType(enum.StrEnum):
    GROUP = "GROUP"
    USER = "USER"

    def visit(self, group: typing.Callable[[], T_Result], user: typing.Callable[[], T_Result]) -> T_Result:
        if self is GetWorkflowsRequestOwnerType.GROUP:
            return group()
        if self is GetWorkflowsRequestOwnerType.USER:
            return user()
