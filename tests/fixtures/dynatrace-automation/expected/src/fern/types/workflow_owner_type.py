

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WorkflowOwnerType(enum.StrEnum):
    """
    * `USER` - USER
    * `GROUP` - GROUP
    """

    USER = "USER"
    GROUP = "GROUP"

    def visit(self, user: typing.Callable[[], T_Result], group: typing.Callable[[], T_Result]) -> T_Result:
        if self is WorkflowOwnerType.USER:
            return user()
        if self is WorkflowOwnerType.GROUP:
            return group()
