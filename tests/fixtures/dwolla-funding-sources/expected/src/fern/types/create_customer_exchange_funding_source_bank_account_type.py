

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerExchangeFundingSourceBankAccountType(enum.StrEnum):
    """
    Type of bank account
    """

    CHECKING = "checking"
    SAVINGS = "savings"

    def visit(self, checking: typing.Callable[[], T_Result], savings: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCustomerExchangeFundingSourceBankAccountType.CHECKING:
            return checking()
        if self is CreateCustomerExchangeFundingSourceBankAccountType.SAVINGS:
            return savings()
