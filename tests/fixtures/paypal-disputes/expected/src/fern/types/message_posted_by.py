

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MessagePostedBy(enum.StrEnum):
    """
    Indicates whether the customer, merchant, or dispute arbiter posted the message.
    """

    BUYER = "BUYER"
    SELLER = "SELLER"
    ARBITER = "ARBITER"

    def visit(
        self,
        buyer: typing.Callable[[], T_Result],
        seller: typing.Callable[[], T_Result],
        arbiter: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MessagePostedBy.BUYER:
            return buyer()
        if self is MessagePostedBy.SELLER:
            return seller()
        if self is MessagePostedBy.ARBITER:
            return arbiter()
