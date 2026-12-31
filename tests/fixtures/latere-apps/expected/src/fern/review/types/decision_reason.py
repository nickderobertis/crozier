

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DecisionReason(enum.StrEnum):
    NOT_WORKING = "not_working"
    SUMMARY_UNCLEAR = "summary_unclear"
    WRONG_CATEGORY = "wrong_category"
    PERSONAL_DATA = "personal_data"
    NOT_ORIGINAL = "not_original"
    AGAINST_RULES = "against_rules"
    ILLEGAL = "illegal"

    def visit(
        self,
        not_working: typing.Callable[[], T_Result],
        summary_unclear: typing.Callable[[], T_Result],
        wrong_category: typing.Callable[[], T_Result],
        personal_data: typing.Callable[[], T_Result],
        not_original: typing.Callable[[], T_Result],
        against_rules: typing.Callable[[], T_Result],
        illegal: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DecisionReason.NOT_WORKING:
            return not_working()
        if self is DecisionReason.SUMMARY_UNCLEAR:
            return summary_unclear()
        if self is DecisionReason.WRONG_CATEGORY:
            return wrong_category()
        if self is DecisionReason.PERSONAL_DATA:
            return personal_data()
        if self is DecisionReason.NOT_ORIGINAL:
            return not_original()
        if self is DecisionReason.AGAINST_RULES:
            return against_rules()
        if self is DecisionReason.ILLEGAL:
            return illegal()
