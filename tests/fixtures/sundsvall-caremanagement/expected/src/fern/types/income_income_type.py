

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IncomeIncomeType(enum.StrEnum):
    """
    The type of income
    """

    OTHER_INCOME = "OTHER_INCOME"
    FINANCIAL_AID_OTHER_MUNICIPALITY = "FINANCIAL_AID_OTHER_MUNICIPALITY"
    SALARY = "SALARY"
    SWISH_DEPOSITS = "SWISH_DEPOSITS"
    OCCUPATIONAL_PENSION_INSURANCE = "OCCUPATIONAL_PENSION_INSURANCE"
    CHILD_SUPPORT = "CHILD_SUPPORT"
    RENT_SHARE_FROM_CHILD = "RENT_SHARE_FROM_CHILD"

    def visit(
        self,
        other_income: typing.Callable[[], T_Result],
        financial_aid_other_municipality: typing.Callable[[], T_Result],
        salary: typing.Callable[[], T_Result],
        swish_deposits: typing.Callable[[], T_Result],
        occupational_pension_insurance: typing.Callable[[], T_Result],
        child_support: typing.Callable[[], T_Result],
        rent_share_from_child: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IncomeIncomeType.OTHER_INCOME:
            return other_income()
        if self is IncomeIncomeType.FINANCIAL_AID_OTHER_MUNICIPALITY:
            return financial_aid_other_municipality()
        if self is IncomeIncomeType.SALARY:
            return salary()
        if self is IncomeIncomeType.SWISH_DEPOSITS:
            return swish_deposits()
        if self is IncomeIncomeType.OCCUPATIONAL_PENSION_INSURANCE:
            return occupational_pension_insurance()
        if self is IncomeIncomeType.CHILD_SUPPORT:
            return child_support()
        if self is IncomeIncomeType.RENT_SHARE_FROM_CHILD:
            return rent_share_from_child()
