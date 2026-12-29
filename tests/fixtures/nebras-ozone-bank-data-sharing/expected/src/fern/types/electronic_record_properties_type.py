

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ElectronicRecordPropertiesType(enum.StrEnum):
    """
    String denoting the type of electronic record
    """

    BANK_ACCOUNT = "bank_account"
    MORTGAGE_ACCOUNT = "mortgage_account"
    FINANCE_ACCOUNT = "finance_account"

    def visit(
        self,
        bank_account: typing.Callable[[], T_Result],
        mortgage_account: typing.Callable[[], T_Result],
        finance_account: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ElectronicRecordPropertiesType.BANK_ACCOUNT:
            return bank_account()
        if self is ElectronicRecordPropertiesType.MORTGAGE_ACCOUNT:
            return mortgage_account()
        if self is ElectronicRecordPropertiesType.FINANCE_ACCOUNT:
            return finance_account()
