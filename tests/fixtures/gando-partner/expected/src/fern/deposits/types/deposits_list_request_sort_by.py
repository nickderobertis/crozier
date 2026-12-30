

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DepositsListRequestSortBy(enum.StrEnum):
    """
    Field to sort deposit results by
    """

    AMOUNT = "amount"
    STATUS = "status"
    RENTAL_CONTRACT = "rentalContract"
    START_AT = "startAt"
    EXPIRES_AT = "expiresAt"
    REFERENCE = "reference"
    CREATED_AT = "createdAt"

    def visit(
        self,
        amount: typing.Callable[[], T_Result],
        status: typing.Callable[[], T_Result],
        rental_contract: typing.Callable[[], T_Result],
        start_at: typing.Callable[[], T_Result],
        expires_at: typing.Callable[[], T_Result],
        reference: typing.Callable[[], T_Result],
        created_at: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DepositsListRequestSortBy.AMOUNT:
            return amount()
        if self is DepositsListRequestSortBy.STATUS:
            return status()
        if self is DepositsListRequestSortBy.RENTAL_CONTRACT:
            return rental_contract()
        if self is DepositsListRequestSortBy.START_AT:
            return start_at()
        if self is DepositsListRequestSortBy.EXPIRES_AT:
            return expires_at()
        if self is DepositsListRequestSortBy.REFERENCE:
            return reference()
        if self is DepositsListRequestSortBy.CREATED_AT:
            return created_at()
