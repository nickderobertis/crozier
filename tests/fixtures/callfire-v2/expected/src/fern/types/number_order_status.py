

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NumberOrderStatus(enum.StrEnum):
    """
    A current status of an order. Available values: NEW, PROCESSING, FINISHED, ERRORED, VOID, WAIT_FOR_PAYMENT, REJECTED
    """

    PROCESSING = "PROCESSING"
    FINISHED = "FINISHED"
    PAYMENT_ERROR = "PAYMENT_ERROR"
    VOID = "VOID"
    WAIT_FOR_PAYMENT = "WAIT_FOR_PAYMENT"
    PARTIALLY_ADJUSTED = "PARTIALLY_ADJUSTED"
    ADJUSTED = "ADJUSTED"
    NEW = "NEW"
    ERRORED = "ERRORED"
    APPROVE_TIER_ONE = "APPROVE_TIER_ONE"
    APPROVE_TIER_TWO = "APPROVE_TIER_TWO"
    REJECTED = "REJECTED"

    def visit(
        self,
        processing: typing.Callable[[], T_Result],
        finished: typing.Callable[[], T_Result],
        payment_error: typing.Callable[[], T_Result],
        void: typing.Callable[[], T_Result],
        wait_for_payment: typing.Callable[[], T_Result],
        partially_adjusted: typing.Callable[[], T_Result],
        adjusted: typing.Callable[[], T_Result],
        new: typing.Callable[[], T_Result],
        errored: typing.Callable[[], T_Result],
        approve_tier_one: typing.Callable[[], T_Result],
        approve_tier_two: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NumberOrderStatus.PROCESSING:
            return processing()
        if self is NumberOrderStatus.FINISHED:
            return finished()
        if self is NumberOrderStatus.PAYMENT_ERROR:
            return payment_error()
        if self is NumberOrderStatus.VOID:
            return void()
        if self is NumberOrderStatus.WAIT_FOR_PAYMENT:
            return wait_for_payment()
        if self is NumberOrderStatus.PARTIALLY_ADJUSTED:
            return partially_adjusted()
        if self is NumberOrderStatus.ADJUSTED:
            return adjusted()
        if self is NumberOrderStatus.NEW:
            return new()
        if self is NumberOrderStatus.ERRORED:
            return errored()
        if self is NumberOrderStatus.APPROVE_TIER_ONE:
            return approve_tier_one()
        if self is NumberOrderStatus.APPROVE_TIER_TWO:
            return approve_tier_two()
        if self is NumberOrderStatus.REJECTED:
            return rejected()
