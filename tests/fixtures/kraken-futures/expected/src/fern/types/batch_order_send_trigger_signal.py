

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchOrderSendTriggerSignal(enum.StrEnum):
    MARK = "mark"
    SPOT = "spot"
    LAST = "last"

    def visit(
        self,
        mark: typing.Callable[[], T_Result],
        spot: typing.Callable[[], T_Result],
        last: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchOrderSendTriggerSignal.MARK:
            return mark()
        if self is BatchOrderSendTriggerSignal.SPOT:
            return spot()
        if self is BatchOrderSendTriggerSignal.LAST:
            return last()
