

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeCustomerByIdCustomerCategory(enum.StrEnum):
    """
    Category of Party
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
        if self is CbuaeCustomerByIdCustomerCategory.RETAIL:
            return retail()
        if self is CbuaeCustomerByIdCustomerCategory.SME:
            return sme()
        if self is CbuaeCustomerByIdCustomerCategory.CORPORATE:
            return corporate()
