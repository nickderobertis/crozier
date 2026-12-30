

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory(enum.StrEnum):
    """
    The query list category.
    """

    UNKNOWN = "UNKNOWN"
    CALENDAR = "CALENDAR"
    DOCUMENT = "DOCUMENT"
    PEOPLE = "PEOPLE"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        document: typing.Callable[[], T_Result],
        people: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory.UNKNOWN:
            return unknown()
        if self is EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory.CALENDAR:
            return calendar()
        if self is EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory.DOCUMENT:
            return document()
        if self is EnterpriseTopazSidekickAnswerSuggestedQueryCategoryCategory.PEOPLE:
            return people()
