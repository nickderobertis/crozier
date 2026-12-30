

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ServiceDetailsServiceStarted(enum.StrEnum):
    """
    Indicates whether the service was started or cancelled.
    """

    YES = "YES"
    NO = "NO"
    CANCELLED = "CANCELLED"

    def visit(
        self,
        yes: typing.Callable[[], T_Result],
        no: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ServiceDetailsServiceStarted.YES:
            return yes()
        if self is ServiceDetailsServiceStarted.NO:
            return no()
        if self is ServiceDetailsServiceStarted.CANCELLED:
            return cancelled()
