

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TargetRuleBetter(enum.StrEnum):
    LOWER = "lower"
    HIGHER = "higher"

    def visit(self, lower: typing.Callable[[], T_Result], higher: typing.Callable[[], T_Result]) -> T_Result:
        if self is TargetRuleBetter.LOWER:
            return lower()
        if self is TargetRuleBetter.HIGHER:
            return higher()
