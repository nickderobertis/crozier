

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateBatchRequestCompletionWindow(enum.StrEnum):
    """
    The time frame within which the batch should be processed. Currently only `24h` is supported.
    """

    TWENTY_FOUR_H = "24h"

    def visit(self, twenty_four_h: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateBatchRequestCompletionWindow.TWENTY_FOUR_H:
            return twenty_four_h()
