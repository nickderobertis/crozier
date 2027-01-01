

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WarningType(enum.StrEnum):
    """
    The warning type (machine code; use typeDisplayName for the label)
    """

    UNHANDLED_INCOME = "UNHANDLED_INCOME"
    INCOME_CHANGE = "INCOME_CHANGE"
    MISSING_SSBTEK = "MISSING_SSBTEK"
    NEW_INCOME = "NEW_INCOME"
    NEW_EXPENSE = "NEW_EXPENSE"
    NEW_PERSON = "NEW_PERSON"
    INCOME_DROPPED = "INCOME_DROPPED"
    HOUSEHOLD_CHANGE = "HOUSEHOLD_CHANGE"
    HOUSING_COST_CHANGE = "HOUSING_COST_CHANGE"
    EXPENSE_REVIEW = "EXPENSE_REVIEW"
    EXPENSE_CAPPED = "EXPENSE_CAPPED"

    def visit(
        self,
        unhandled_income: typing.Callable[[], T_Result],
        income_change: typing.Callable[[], T_Result],
        missing_ssbtek: typing.Callable[[], T_Result],
        new_income: typing.Callable[[], T_Result],
        new_expense: typing.Callable[[], T_Result],
        new_person: typing.Callable[[], T_Result],
        income_dropped: typing.Callable[[], T_Result],
        household_change: typing.Callable[[], T_Result],
        housing_cost_change: typing.Callable[[], T_Result],
        expense_review: typing.Callable[[], T_Result],
        expense_capped: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WarningType.UNHANDLED_INCOME:
            return unhandled_income()
        if self is WarningType.INCOME_CHANGE:
            return income_change()
        if self is WarningType.MISSING_SSBTEK:
            return missing_ssbtek()
        if self is WarningType.NEW_INCOME:
            return new_income()
        if self is WarningType.NEW_EXPENSE:
            return new_expense()
        if self is WarningType.NEW_PERSON:
            return new_person()
        if self is WarningType.INCOME_DROPPED:
            return income_dropped()
        if self is WarningType.HOUSEHOLD_CHANGE:
            return household_change()
        if self is WarningType.HOUSING_COST_CHANGE:
            return housing_cost_change()
        if self is WarningType.EXPENSE_REVIEW:
            return expense_review()
        if self is WarningType.EXPENSE_CAPPED:
            return expense_capped()
