

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppHealth(enum.StrEnum):
    """
    The health of the app's live deploy; `none` when it has none.
    """

    NONE = "none"
    READY = "ready"
    DEGRADED = "degraded"
    CRASHLOOP = "crashloop"
    SLEEPING = "sleeping"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        degraded: typing.Callable[[], T_Result],
        crashloop: typing.Callable[[], T_Result],
        sleeping: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppHealth.NONE:
            return none()
        if self is AppHealth.READY:
            return ready()
        if self is AppHealth.DEGRADED:
            return degraded()
        if self is AppHealth.CRASHLOOP:
            return crashloop()
        if self is AppHealth.SLEEPING:
            return sleeping()
