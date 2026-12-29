

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelCachePromptTtl(enum.StrEnum):
    FIVE_M = "5m"
    ONE_H = "1h"

    def visit(self, five_m: typing.Callable[[], T_Result], one_h: typing.Callable[[], T_Result]) -> T_Result:
        if self is ModelCachePromptTtl.FIVE_M:
            return five_m()
        if self is ModelCachePromptTtl.ONE_H:
            return one_h()
