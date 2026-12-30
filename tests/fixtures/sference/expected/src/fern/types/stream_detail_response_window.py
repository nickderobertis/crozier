

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class StreamDetailResponseWindow(enum.StrEnum):
    TWENTY_FOUR_H = "24h"

    def visit(self, twenty_four_h: typing.Callable[[], T_Result]) -> T_Result:
        if self is StreamDetailResponseWindow.TWENTY_FOUR_H:
            return twenty_four_h()
