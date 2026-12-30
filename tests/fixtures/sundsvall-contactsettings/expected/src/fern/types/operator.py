

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Operator(enum.StrEnum):
    """
    Operator model
    """

    EQUALS = "EQUALS"
    NOT_EQUALS = "NOT_EQUALS"

    def visit(self, equals: typing.Callable[[], T_Result], not_equals: typing.Callable[[], T_Result]) -> T_Result:
        if self is Operator.EQUALS:
            return equals()
        if self is Operator.NOT_EQUALS:
            return not_equals()
