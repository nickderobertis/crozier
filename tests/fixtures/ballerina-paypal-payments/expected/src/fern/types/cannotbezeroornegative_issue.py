

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CannotbezeroornegativeIssue(enum.StrEnum):
    CANNOT_BE_ZERO_OR_NEGATIVE = "CANNOT_BE_ZERO_OR_NEGATIVE"

    def visit(self, cannot_be_zero_or_negative: typing.Callable[[], T_Result]) -> T_Result:
        if self is CannotbezeroornegativeIssue.CANNOT_BE_ZERO_OR_NEGATIVE:
            return cannot_be_zero_or_negative()
