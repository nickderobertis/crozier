

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationActionType(enum.StrEnum):
    """
    Operation that is being performed on the MEC application instance.
    """

    STOPPING = "STOPPING"
    TERMINATING = "TERMINATING"

    def visit(self, stopping: typing.Callable[[], T_Result], terminating: typing.Callable[[], T_Result]) -> T_Result:
        if self is OperationActionType.STOPPING:
            return stopping()
        if self is OperationActionType.TERMINATING:
            return terminating()
