

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCreditorCreditorAccountType(enum.StrEnum):
    """
    The Creditor (Payee) Type, based on an allowed list.
    """

    INDIVIDUAL = "Individual"
    MERCHANT = "Merchant"
    BUSINESS = "Business"
    CHARITY = "Charity"
    GOVERNMENT_BODY = "GovernmentBody"
    OTHER = "Other"

    def visit(
        self,
        individual: typing.Callable[[], T_Result],
        merchant: typing.Callable[[], T_Result],
        business: typing.Callable[[], T_Result],
        charity: typing.Callable[[], T_Result],
        government_body: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeCreditorCreditorAccountType.INDIVIDUAL:
            return individual()
        if self is AeCreditorCreditorAccountType.MERCHANT:
            return merchant()
        if self is AeCreditorCreditorAccountType.BUSINESS:
            return business()
        if self is AeCreditorCreditorAccountType.CHARITY:
            return charity()
        if self is AeCreditorCreditorAccountType.GOVERNMENT_BODY:
            return government_body()
        if self is AeCreditorCreditorAccountType.OTHER:
            return other()
