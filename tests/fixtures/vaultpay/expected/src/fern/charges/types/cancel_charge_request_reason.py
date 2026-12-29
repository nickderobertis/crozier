

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CancelChargeRequestReason(enum.StrEnum):
    """
    Reason for cancellation
    """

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
        if self is CancelChargeRequestReason.DUPLICATE:
            return duplicate()
        if self is CancelChargeRequestReason.FRAUDULENT:
            return fraudulent()
        if self is CancelChargeRequestReason.REQUESTED_BY_CUSTOMER:
            return requested_by_customer()
        if self is CancelChargeRequestReason.OTHER:
            return other()
