

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IncomeRecipient(enum.StrEnum):
    """
    Who received the income
    """

    APPLICANT = "APPLICANT"
    CO_APPLICANT = "CO_APPLICANT"

    def visit(self, applicant: typing.Callable[[], T_Result], co_applicant: typing.Callable[[], T_Result]) -> T_Result:
        if self is IncomeRecipient.APPLICANT:
            return applicant()
        if self is IncomeRecipient.CO_APPLICANT:
            return co_applicant()
