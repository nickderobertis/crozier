

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CancelResponseStatus(enum.StrEnum):
    """
    The status of the order cancellation.
    """

    CANCELLED = "cancelled"
    FILLED = "filled"
    NOT_FOUND = "notFound"

    def visit(
        self,
        cancelled: typing.Callable[[], T_Result],
        filled: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CancelResponseStatus.CANCELLED:
            return cancelled()
        if self is CancelResponseStatus.FILLED:
            return filled()
        if self is CancelResponseStatus.NOT_FOUND:
            return not_found()
