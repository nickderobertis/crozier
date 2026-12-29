

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderRequestTriggerSignal(enum.StrEnum):
    """
    The signal used for triggering stp, take_profit, or trailing_stop orders.
    """

    MARK = "mark"
    SPOT = "spot"
    LAST = "last"

    def visit(
        self,
        mark: typing.Callable[[], T_Result],
        spot: typing.Callable[[], T_Result],
        last: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SendOrderRequestTriggerSignal.MARK:
            return mark()
        if self is SendOrderRequestTriggerSignal.SPOT:
            return spot()
        if self is SendOrderRequestTriggerSignal.LAST:
            return last()
