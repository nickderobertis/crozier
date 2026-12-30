

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderStatusStatus(enum.StrEnum):
    """
    Status of the order as per the allowed status types.
    """

    UNTRACKED = "Untracked"
    AWAITING_FULFILMENT = "AwaitingFulfilment"
    AWAITING_PREPARATION = "AwaitingPreparation"
    AWAITING_SHIPMENT = "AwaitingShipment"
    SHIPPED = "Shipped"
    ARRIVING = "Arriving"
    DELIVERED = "Delivered"
    REPLACEMENT_REQUESTED = "ReplacementRequested"
    LOST_DEVICE = "LostDevice"
    DECLINED = "Declined"
    RETURN_INITIATED = "ReturnInitiated"
    AWAITING_RETURN_SHIPMENT = "AwaitingReturnShipment"
    SHIPPED_BACK = "ShippedBack"
    COLLECTED_AT_MICROSOFT = "CollectedAtMicrosoft"

    def visit(
        self,
        untracked: typing.Callable[[], T_Result],
        awaiting_fulfilment: typing.Callable[[], T_Result],
        awaiting_preparation: typing.Callable[[], T_Result],
        awaiting_shipment: typing.Callable[[], T_Result],
        shipped: typing.Callable[[], T_Result],
        arriving: typing.Callable[[], T_Result],
        delivered: typing.Callable[[], T_Result],
        replacement_requested: typing.Callable[[], T_Result],
        lost_device: typing.Callable[[], T_Result],
        declined: typing.Callable[[], T_Result],
        return_initiated: typing.Callable[[], T_Result],
        awaiting_return_shipment: typing.Callable[[], T_Result],
        shipped_back: typing.Callable[[], T_Result],
        collected_at_microsoft: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrderStatusStatus.UNTRACKED:
            return untracked()
        if self is OrderStatusStatus.AWAITING_FULFILMENT:
            return awaiting_fulfilment()
        if self is OrderStatusStatus.AWAITING_PREPARATION:
            return awaiting_preparation()
        if self is OrderStatusStatus.AWAITING_SHIPMENT:
            return awaiting_shipment()
        if self is OrderStatusStatus.SHIPPED:
            return shipped()
        if self is OrderStatusStatus.ARRIVING:
            return arriving()
        if self is OrderStatusStatus.DELIVERED:
            return delivered()
        if self is OrderStatusStatus.REPLACEMENT_REQUESTED:
            return replacement_requested()
        if self is OrderStatusStatus.LOST_DEVICE:
            return lost_device()
        if self is OrderStatusStatus.DECLINED:
            return declined()
        if self is OrderStatusStatus.RETURN_INITIATED:
            return return_initiated()
        if self is OrderStatusStatus.AWAITING_RETURN_SHIPMENT:
            return awaiting_return_shipment()
        if self is OrderStatusStatus.SHIPPED_BACK:
            return shipped_back()
        if self is OrderStatusStatus.COLLECTED_AT_MICROSOFT:
            return collected_at_microsoft()
