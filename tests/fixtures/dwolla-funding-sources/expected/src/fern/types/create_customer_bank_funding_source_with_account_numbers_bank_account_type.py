

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType(enum.StrEnum):
    """
    Type of bank account
    """

    CHECKING = "checking"
    SAVINGS = "savings"
    GENERAL_LEDGER = "general-ledger"
    LOAN = "loan"

    def visit(
        self,
        checking: typing.Callable[[], T_Result],
        savings: typing.Callable[[], T_Result],
        general_ledger: typing.Callable[[], T_Result],
        loan: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.CHECKING:
            return checking()
        if self is CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.SAVINGS:
            return savings()
        if self is CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.GENERAL_LEDGER:
            return general_ledger()
        if self is CreateCustomerBankFundingSourceWithAccountNumbersBankAccountType.LOAN:
            return loan()
