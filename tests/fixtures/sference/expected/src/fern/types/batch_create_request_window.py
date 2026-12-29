

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchCreateRequestWindow(enum.StrEnum):
    """
    Completion window for every row in the batch (`"24h"` is the only supported value).
    """

    TWENTY_FOUR_H = "24h"

    def visit(self, twenty_four_h: typing.Callable[[], T_Result]) -> T_Result:
        if self is BatchCreateRequestWindow.TWENTY_FOUR_H:
            return twenty_four_h()
