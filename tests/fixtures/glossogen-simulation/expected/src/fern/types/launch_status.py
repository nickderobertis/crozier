

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LaunchStatus(enum.StrEnum):
    """
    Status value for subprocess launch responses.
    """

    STARTED = "started"

    def visit(self, started: typing.Callable[[], T_Result]) -> T_Result:
        if self is LaunchStatus.STARTED:
            return started()
