

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValidationLevel(enum.StrEnum):
    """
    Validation levels.
    """

    BASIC = "basic"
    STANDARD = "standard"
    STRICT = "strict"

    def visit(
        self,
        basic: typing.Callable[[], T_Result],
        standard: typing.Callable[[], T_Result],
        strict: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValidationLevel.BASIC:
            return basic()
        if self is ValidationLevel.STANDARD:
            return standard()
        if self is ValidationLevel.STRICT:
            return strict()
