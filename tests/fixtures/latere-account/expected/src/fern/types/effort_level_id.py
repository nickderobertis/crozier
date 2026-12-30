

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EffortLevelId(enum.StrEnum):
    """
    The level's id.
    """

    QUICK = "quick"
    THOROUGH = "thorough"
    SUSTAINED = "sustained"

    def visit(
        self,
        quick: typing.Callable[[], T_Result],
        thorough: typing.Callable[[], T_Result],
        sustained: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EffortLevelId.QUICK:
            return quick()
        if self is EffortLevelId.THOROUGH:
            return thorough()
        if self is EffortLevelId.SUSTAINED:
            return sustained()
