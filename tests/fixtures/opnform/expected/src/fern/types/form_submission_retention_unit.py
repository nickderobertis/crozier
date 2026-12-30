

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormSubmissionRetentionUnit(enum.StrEnum):
    """
    Calendar unit used by submission_retention_value. Both retention fields must be provided together.
    """

    DAY = "day"
    WEEK = "week"
    MONTH = "month"
    YEAR = "year"

    def visit(
        self,
        day: typing.Callable[[], T_Result],
        week: typing.Callable[[], T_Result],
        month: typing.Callable[[], T_Result],
        year: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FormSubmissionRetentionUnit.DAY:
            return day()
        if self is FormSubmissionRetentionUnit.WEEK:
            return week()
        if self is FormSubmissionRetentionUnit.MONTH:
            return month()
        if self is FormSubmissionRetentionUnit.YEAR:
            return year()
