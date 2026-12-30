

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersDateTypeSubType(enum.StrEnum):
    DATE_TIME_DEFAULT = "DATE_TIME_DEFAULT"
    DATE_ONLY = "DATE_ONLY"
    DATE_WITH_DAY_OF_WEEK = "DATE_WITH_DAY_OF_WEEK"
    DATE_YEAR_ONLY = "DATE_YEAR_ONLY"
    DATE_MONTH_ONLY = "DATE_MONTH_ONLY"

    def visit(
        self,
        date_time_default: typing.Callable[[], T_Result],
        date_only: typing.Callable[[], T_Result],
        date_with_day_of_week: typing.Callable[[], T_Result],
        date_year_only: typing.Callable[[], T_Result],
        date_month_only: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersDateTypeSubType.DATE_TIME_DEFAULT:
            return date_time_default()
        if self is KnowledgeAnswersDateTypeSubType.DATE_ONLY:
            return date_only()
        if self is KnowledgeAnswersDateTypeSubType.DATE_WITH_DAY_OF_WEEK:
            return date_with_day_of_week()
        if self is KnowledgeAnswersDateTypeSubType.DATE_YEAR_ONLY:
            return date_year_only()
        if self is KnowledgeAnswersDateTypeSubType.DATE_MONTH_ONLY:
            return date_month_only()
