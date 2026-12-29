

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ParsePlanLevel(enum.StrEnum):
    """
    Enum for the Parse plan level.
    """

    DEFAULT = "DEFAULT"
    PREMIUM = "PREMIUM"

    def visit(self, default: typing.Callable[[], T_Result], premium: typing.Callable[[], T_Result]) -> T_Result:
        if self is ParsePlanLevel.DEFAULT:
            return default()
        if self is ParsePlanLevel.PREMIUM:
            return premium()
