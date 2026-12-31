

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FinancialAssistanceDataApplicationType(enum.StrEnum):
    """
    The type of application
    """

    NEW = "NEW"
    RENEWAL = "RENEWAL"
    SUPPLEMENTARY = "SUPPLEMENTARY"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        renewal: typing.Callable[[], T_Result],
        supplementary: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FinancialAssistanceDataApplicationType.NEW:
            return new()
        if self is FinancialAssistanceDataApplicationType.RENEWAL:
            return renewal()
        if self is FinancialAssistanceDataApplicationType.SUPPLEMENTARY:
            return supplementary()
