

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeAccountAccessOpenFinanceBillingPostUserType(enum.StrEnum):
    """
    Type of Customer
    """

    RETAIL = "Retail"
    SME = "SME"
    CORPORATE = "Corporate"

    def visit(
        self,
        retail: typing.Callable[[], T_Result],
        sme: typing.Callable[[], T_Result],
        corporate: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeAccountAccessOpenFinanceBillingPostUserType.RETAIL:
            return retail()
        if self is AeAccountAccessOpenFinanceBillingPostUserType.SME:
            return sme()
        if self is AeAccountAccessOpenFinanceBillingPostUserType.CORPORATE:
            return corporate()
