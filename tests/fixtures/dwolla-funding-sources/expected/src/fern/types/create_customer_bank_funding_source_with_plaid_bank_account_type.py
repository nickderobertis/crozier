

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerBankFundingSourceWithPlaidBankAccountType(enum.StrEnum):
    """
    Type of bank account
    """

    CHECKING = "checking"
    SAVINGS = "savings"

    def visit(self, checking: typing.Callable[[], T_Result], savings: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCustomerBankFundingSourceWithPlaidBankAccountType.CHECKING:
            return checking()
        if self is CreateCustomerBankFundingSourceWithPlaidBankAccountType.SAVINGS:
            return savings()
