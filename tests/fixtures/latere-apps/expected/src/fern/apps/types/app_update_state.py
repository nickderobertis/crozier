

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class AppUpdateState(enum.StrEnum):
    """
    `paused` pauses an active app and `active` resumes a paused one. The state the app already has changes nothing.
    """

    ACTIVE = "active"
    PAUSED = "paused"

    def visit(self, active: typing.Callable[[], T_Result], paused: typing.Callable[[], T_Result]) -> T_Result:
        if self is AppUpdateState.ACTIVE:
            return active()
        if self is AppUpdateState.PAUSED:
            return paused()
