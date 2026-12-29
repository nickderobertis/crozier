

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ContextTypeItem(enum.StrEnum):
    UNKNOWN_CARD_TYPE = "UNKNOWN_CARD_TYPE"
    HOMEPAGE_CARD = "HOMEPAGE_CARD"
    ANSWER_CARD = "ANSWER_CARD"
    RHS_CARD = "RHS_CARD"

    def visit(
        self,
        unknown_card_type: typing.Callable[[], T_Result],
        homepage_card: typing.Callable[[], T_Result],
        answer_card: typing.Callable[[], T_Result],
        rhs_card: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ContextTypeItem.UNKNOWN_CARD_TYPE:
            return unknown_card_type()
        if self is ContextTypeItem.HOMEPAGE_CARD:
            return homepage_card()
        if self is ContextTypeItem.ANSWER_CARD:
            return answer_card()
        if self is ContextTypeItem.RHS_CARD:
            return rhs_card()
