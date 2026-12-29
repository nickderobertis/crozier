

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TaskPingAllOfAction(enum.StrEnum):
    """
    The ping task
    """

    PING = "ping"

    def visit(self, ping: typing.Callable[[], T_Result]) -> T_Result:
        if self is TaskPingAllOfAction.PING:
            return ping()
