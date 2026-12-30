

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CreateRefundRequestReason(enum.StrEnum):
    DUPLICATE = "duplicate"
    FRAUDULENT = "fraudulent"
    REQUESTED_BY_CUSTOMER = "requested_by_customer"
    OTHER = "other"

    def visit(
        self,
        duplicate: typing.Callable[[], T_Result],
        fraudulent: typing.Callable[[], T_Result],
        requested_by_customer: typing.Callable[[], T_Result],
        other: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CreateRefundRequestReason.DUPLICATE:
            return duplicate()
        if self is CreateRefundRequestReason.FRAUDULENT:
            return fraudulent()
        if self is CreateRefundRequestReason.REQUESTED_BY_CUSTOMER:
            return requested_by_customer()
        if self is CreateRefundRequestReason.OTHER:
            return other()
