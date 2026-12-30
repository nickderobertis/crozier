

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Status(enum.StrEnum):
    """
    The overall status of the dispute, constant for all the parties involved at anytime during the dispute lifecycle.
    """

    OPEN = "OPEN"
    WAITING_FOR_BUYER_RESPONSE = "WAITING_FOR_BUYER_RESPONSE"
    WAITING_FOR_SELLER_RESPONSE = "WAITING_FOR_SELLER_RESPONSE"
    UNDER_REVIEW = "UNDER_REVIEW"
    RESOLVED = "RESOLVED"
    OTHER = "OTHER"

    def visit(
        self,
        open: typing.Callable[[], T_Result],
        waiting_for_buyer_response: typing.Callable[[], T_Result],
        waiting_for_seller_response: typing.Callable[[], T_Result],
        under_review: typing.Callable[[], T_Result],
        resolved: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Status.OPEN:
            return open()
        if self is Status.WAITING_FOR_BUYER_RESPONSE:
            return waiting_for_buyer_response()
        if self is Status.WAITING_FOR_SELLER_RESPONSE:
            return waiting_for_seller_response()
        if self is Status.UNDER_REVIEW:
            return under_review()
        if self is Status.RESOLVED:
            return resolved()
        if self is Status.OTHER:
            return other()
