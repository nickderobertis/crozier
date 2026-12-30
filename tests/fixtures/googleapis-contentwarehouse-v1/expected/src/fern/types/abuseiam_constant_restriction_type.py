

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AbuseiamConstantRestrictionType(enum.StrEnum):
    """
    A constant of type TRUE always applies, and of type FALSE never applies.
    """

    ALWAYS_TRUE = "ALWAYS_TRUE"
    ALWAYS_FALSE = "ALWAYS_FALSE"

    def visit(
        self, always_true: typing.Callable[[], T_Result], always_false: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AbuseiamConstantRestrictionType.ALWAYS_TRUE:
            return always_true()
        if self is AbuseiamConstantRestrictionType.ALWAYS_FALSE:
            return always_false()
