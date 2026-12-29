

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CardFailureDeclineCode(enum.StrEnum):
    GENERIC_DECLINE = "generic_decline"
    INSUFFICIENT_FUNDS = "insufficient_funds"
    LOST_CARD = "lost_card"
    STOLEN_CARD = "stolen_card"
    EXPIRED_CARD = "expired_card"
    INCORRECT_CVC = "incorrect_cvc"
    PROCESSING_ERROR = "processing_error"
    DO_NOT_HONOR = "do_not_honor"

    def visit(
        self,
        generic_decline: typing.Callable[[], T_Result],
        insufficient_funds: typing.Callable[[], T_Result],
        lost_card: typing.Callable[[], T_Result],
        stolen_card: typing.Callable[[], T_Result],
        expired_card: typing.Callable[[], T_Result],
        incorrect_cvc: typing.Callable[[], T_Result],
        processing_error: typing.Callable[[], T_Result],
        do_not_honor: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CardFailureDeclineCode.GENERIC_DECLINE:
            return generic_decline()
        if self is CardFailureDeclineCode.INSUFFICIENT_FUNDS:
            return insufficient_funds()
        if self is CardFailureDeclineCode.LOST_CARD:
            return lost_card()
        if self is CardFailureDeclineCode.STOLEN_CARD:
            return stolen_card()
        if self is CardFailureDeclineCode.EXPIRED_CARD:
            return expired_card()
        if self is CardFailureDeclineCode.INCORRECT_CVC:
            return incorrect_cvc()
        if self is CardFailureDeclineCode.PROCESSING_ERROR:
            return processing_error()
        if self is CardFailureDeclineCode.DO_NOT_HONOR:
            return do_not_honor()
