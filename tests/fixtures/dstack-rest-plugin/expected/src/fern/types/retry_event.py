

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RetryEvent(enum.StrEnum):
    """
    An enumeration.
    """

    NO_CAPACITY = "no-capacity"
    INTERRUPTION = "interruption"
    ERROR = "error"

    def visit(
        self,
        no_capacity: typing.Callable[[], T_Result],
        interruption: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RetryEvent.NO_CAPACITY:
            return no_capacity()
        if self is RetryEvent.INTERRUPTION:
            return interruption()
        if self is RetryEvent.ERROR:
            return error()
