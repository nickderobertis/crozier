

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NormExpenseRowOrigin(enum.StrEnum):
    """
    Who created the row: the process or a caseworker
    """

    SYSTEM = "SYSTEM"
    CASEWORKER = "CASEWORKER"

    def visit(self, system: typing.Callable[[], T_Result], caseworker: typing.Callable[[], T_Result]) -> T_Result:
        if self is NormExpenseRowOrigin.SYSTEM:
            return system()
        if self is NormExpenseRowOrigin.CASEWORKER:
            return caseworker()
