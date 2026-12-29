

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection(enum.StrEnum):
    UP = "Up"
    DOWN = "Down"
    BOTH = "Both"

    def visit(
        self,
        up: typing.Callable[[], T_Result],
        down: typing.Callable[[], T_Result],
        both: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection.UP:
            return up()
        if self is AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection.DOWN:
            return down()
        if self is AeDebtorIndicatorsUserBehaviorScrollBehaviorDirection.BOTH:
            return both()
