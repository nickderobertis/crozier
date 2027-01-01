

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateWarningRequestType(enum.StrEnum):
    """
    The warning type
    """

    UNHANDLED_INCOME = "UNHANDLED_INCOME"
    INCOME_CHANGE = "INCOME_CHANGE"
    MISSING_SSBTEK = "MISSING_SSBTEK"
    NEW_INCOME = "NEW_INCOME"
    NEW_EXPENSE = "NEW_EXPENSE"
    NEW_PERSON = "NEW_PERSON"
    INCOME_DROPPED = "INCOME_DROPPED"
    HOUSEHOLD_CHANGE = "HOUSEHOLD_CHANGE"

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
    ) -> T_Result:
        if self is CreateWarningRequestType.UNHANDLED_INCOME:
            return unhandled_income()
        if self is CreateWarningRequestType.INCOME_CHANGE:
            return income_change()
        if self is CreateWarningRequestType.MISSING_SSBTEK:
            return missing_ssbtek()
        if self is CreateWarningRequestType.NEW_INCOME:
            return new_income()
        if self is CreateWarningRequestType.NEW_EXPENSE:
            return new_expense()
        if self is CreateWarningRequestType.NEW_PERSON:
            return new_person()
        if self is CreateWarningRequestType.INCOME_DROPPED:
            return income_dropped()
        if self is CreateWarningRequestType.HOUSEHOLD_CHANGE:
            return household_change()
