

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class LoadStrategyType(enum.StrEnum):
    PERCENT_OF = "PERCENT_OF"

    def visit(self, percent_of: typing.Callable[[], T_Result]) -> T_Result:
        if self is LoadStrategyType.PERCENT_OF:
            return percent_of()
