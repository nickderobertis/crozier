

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValidationResult(enum.StrEnum):
    VALID = "VALID"
    INVALID = "INVALID"
    NOT_AVAILABLE = "NOT_AVAILABLE"

    def visit(
        self,
        valid: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
        not_available: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValidationResult.VALID:
            return valid()
        if self is ValidationResult.INVALID:
            return invalid()
        if self is ValidationResult.NOT_AVAILABLE:
            return not_available()
