

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class State(enum.StrEnum):
    """
    Chat state notifications, e.g. "is typing..."
    """

    ACTIVE = "active"
    INACTIVE = "inactive"
    GONE = "gone"
    COMPOSING = "composing"
    PAUSED = "paused"

    def visit(
        self,
        active: typing.Callable[[], T_Result],
        inactive: typing.Callable[[], T_Result],
        gone: typing.Callable[[], T_Result],
        composing: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is State.ACTIVE:
            return active()
        if self is State.INACTIVE:
            return inactive()
        if self is State.GONE:
            return gone()
        if self is State.COMPOSING:
            return composing()
        if self is State.PAUSED:
            return paused()
