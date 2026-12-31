

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CreateCustomerVirtualAccountFundingSourceBankAccountType(enum.StrEnum):
    """
    Type of bank account. Must be "checking" for Virtual Account Numbers.
    """

    CHECKING = "checking"

    def visit(self, checking: typing.Callable[[], T_Result]) -> T_Result:
        if self is CreateCustomerVirtualAccountFundingSourceBankAccountType.CHECKING:
            return checking()
