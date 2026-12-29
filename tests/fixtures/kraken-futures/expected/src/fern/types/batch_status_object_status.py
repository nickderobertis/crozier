

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class BatchStatusObjectStatus(enum.StrEnum):
    """
    The status of the order.
    """

    PLACED = "placed"
    CANCELLED = "cancelled"
    INVALID_ORDER_TYPE = "invalidOrderType"
    INVALID_SIDE = "invalidSide"
    INVALID_SIZE = "invalidSize"
    INVALID_PRICE = "invalidPrice"
    INSUFFICIENT_AVAILABLE_FUNDS = "insufficientAvailableFunds"
    SELF_FILL = "selfFill"
    TOO_MANY_SMALL_ORDERS = "tooManySmallOrders"
    MARKET_SUSPENDED = "marketSuspended"
    MARKET_INACTIVE = "marketInactive"
    CLIENT_ORDER_ID_ALREADY_EXIST = "clientOrderIdAlreadyExist"
    CLIENT_ORDER_ID_TOO_LONG = "clientOrderIdTooLong"
    OUTSIDE_PRICE_COLLAR = "outsidePriceCollar"
    POST_WOULD_EXECUTE = "postWouldExecute"
    IOC_WOULD_NOT_EXECUTE = "iocWouldNotExecute"

    def visit(
        self,
        placed: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        invalid_order_type: typing.Callable[[], T_Result],
        invalid_side: typing.Callable[[], T_Result],
        invalid_size: typing.Callable[[], T_Result],
        invalid_price: typing.Callable[[], T_Result],
        insufficient_available_funds: typing.Callable[[], T_Result],
        self_fill: typing.Callable[[], T_Result],
        too_many_small_orders: typing.Callable[[], T_Result],
        market_suspended: typing.Callable[[], T_Result],
        market_inactive: typing.Callable[[], T_Result],
        client_order_id_already_exist: typing.Callable[[], T_Result],
        client_order_id_too_long: typing.Callable[[], T_Result],
        outside_price_collar: typing.Callable[[], T_Result],
        post_would_execute: typing.Callable[[], T_Result],
        ioc_would_not_execute: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is BatchStatusObjectStatus.PLACED:
            return placed()
        if self is BatchStatusObjectStatus.CANCELLED:
            return cancelled()
        if self is BatchStatusObjectStatus.INVALID_ORDER_TYPE:
            return invalid_order_type()
        if self is BatchStatusObjectStatus.INVALID_SIDE:
            return invalid_side()
        if self is BatchStatusObjectStatus.INVALID_SIZE:
            return invalid_size()
        if self is BatchStatusObjectStatus.INVALID_PRICE:
            return invalid_price()
        if self is BatchStatusObjectStatus.INSUFFICIENT_AVAILABLE_FUNDS:
            return insufficient_available_funds()
        if self is BatchStatusObjectStatus.SELF_FILL:
            return self_fill()
        if self is BatchStatusObjectStatus.TOO_MANY_SMALL_ORDERS:
            return too_many_small_orders()
        if self is BatchStatusObjectStatus.MARKET_SUSPENDED:
            return market_suspended()
        if self is BatchStatusObjectStatus.MARKET_INACTIVE:
            return market_inactive()
        if self is BatchStatusObjectStatus.CLIENT_ORDER_ID_ALREADY_EXIST:
            return client_order_id_already_exist()
        if self is BatchStatusObjectStatus.CLIENT_ORDER_ID_TOO_LONG:
            return client_order_id_too_long()
        if self is BatchStatusObjectStatus.OUTSIDE_PRICE_COLLAR:
            return outside_price_collar()
        if self is BatchStatusObjectStatus.POST_WOULD_EXECUTE:
            return post_would_execute()
        if self is BatchStatusObjectStatus.IOC_WOULD_NOT_EXECUTE:
            return ioc_would_not_execute()
