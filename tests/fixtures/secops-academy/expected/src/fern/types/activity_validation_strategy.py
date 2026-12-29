

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ActivityValidationStrategy(enum.StrEnum):
    EXACT_MATCH = "exact_match"
    KEYWORD_MATCH = "keyword_match"
    PREDEFINED_LIST = "predefined_list"

    def visit(
        self,
        exact_match: typing.Callable[[], T_Result],
        keyword_match: typing.Callable[[], T_Result],
        predefined_list: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ActivityValidationStrategy.EXACT_MATCH:
            return exact_match()
        if self is ActivityValidationStrategy.KEYWORD_MATCH:
            return keyword_match()
        if self is ActivityValidationStrategy.PREDEFINED_LIST:
            return predefined_list()
