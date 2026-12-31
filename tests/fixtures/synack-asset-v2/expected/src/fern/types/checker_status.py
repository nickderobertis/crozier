

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CheckerStatus(enum.StrEnum):
    """
    Status reported by automated checkers.
    """

    UNCHECKED = "unchecked"
    INVALID = "invalid"
    VALID = "valid"

    def visit(
        self,
        unchecked: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        valid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CheckerStatus.UNCHECKED:
            return unchecked()
        if self is CheckerStatus.INVALID:
            return invalid()
        if self is CheckerStatus.VALID:
            return valid()
