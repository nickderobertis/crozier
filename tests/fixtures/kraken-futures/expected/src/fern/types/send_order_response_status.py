

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SendOrderResponseStatus(enum.StrEnum):
    """
    The status of the order.
    """

    PLACED = "placed"
    PARTIALLY_FILLED = "partiallyFilled"
    FILLED = "filled"
    CANCELLED = "cancelled"
    EDITED = "edited"
    MARKET_SUSPENDED = "marketSuspended"
    MARKET_INACTIVE = "marketInactive"
    INVALID_PRICE = "invalidPrice"
    INVALID_SIZE = "invalidSize"
    TOO_MANY_SMALL_ORDERS = "tooManySmallOrders"
    INSUFFICIENT_AVAILABLE_FUNDS = "insufficientAvailableFunds"
    WOULD_CAUSE_LIQUIDATION = "wouldCauseLiquidation"
    CLIENT_ORDER_ID_ALREADY_EXIST = "clientOrderIdAlreadyExist"
    CLIENT_ORDER_ID_TOO_BIG = "clientOrderIdTooBig"
    MAX_POSITION_VIOLATION = "maxPositionViolation"
    OUTSIDE_PRICE_COLLAR = "outsidePriceCollar"
    WOULD_INCREASE_PRICE_DISLOCATION = "wouldIncreasePriceDislocation"
    NOT_FOUND = "notFound"
    ORDER_FOR_EDIT_NOT_A_STOP = "orderForEditNotAStop"
    ORDER_FOR_EDIT_NOT_FOUND = "orderForEditNotFound"
    POST_WOULD_EXECUTE = "postWouldExecute"
    IOC_WOULD_NOT_EXECUTE = "iocWouldNotExecute"
    SELF_FILL = "selfFill"
    WOULD_NOT_REDUCE_POSITION = "wouldNotReducePosition"
    MARKET_IS_POST_ONLY = "marketIsPostOnly"
    TOO_MANY_ORDERS = "tooManyOrders"
    FIXED_LEVERAGE_TOO_HIGH = "fixedLeverageTooHigh"
    CLIENT_ORDER_ID_INVALID = "clientOrderIdInvalid"
    CANNOT_EDIT_TRIGGER_PRICE_OF_TRAILING_STOP = "cannotEditTriggerPriceOfTrailingStop"
    CANNOT_EDIT_LIMIT_PRICE_OF_TRAILING_STOP = "cannotEditLimitPriceOfTrailingStop"
    WOULD_PROCESS_AFTER_SPECIFIED_TIME = "wouldProcessAfterSpecifiedTime"

    def visit(
        self,
        placed: typing.Callable[[], T_Result],
        partially_filled: typing.Callable[[], T_Result],
        filled: typing.Callable[[], T_Result],
        cancelled: typing.Callable[[], T_Result],
        edited: typing.Callable[[], T_Result],
        market_suspended: typing.Callable[[], T_Result],
        market_inactive: typing.Callable[[], T_Result],
        invalid_price: typing.Callable[[], T_Result],
        invalid_size: typing.Callable[[], T_Result],
        too_many_small_orders: typing.Callable[[], T_Result],
        insufficient_available_funds: typing.Callable[[], T_Result],
        would_cause_liquidation: typing.Callable[[], T_Result],
        client_order_id_already_exist: typing.Callable[[], T_Result],
        client_order_id_too_big: typing.Callable[[], T_Result],
        max_position_violation: typing.Callable[[], T_Result],
        outside_price_collar: typing.Callable[[], T_Result],
        would_increase_price_dislocation: typing.Callable[[], T_Result],
        not_found: typing.Callable[[], T_Result],
        order_for_edit_not_a_stop: typing.Callable[[], T_Result],
        order_for_edit_not_found: typing.Callable[[], T_Result],
        post_would_execute: typing.Callable[[], T_Result],
        ioc_would_not_execute: typing.Callable[[], T_Result],
        self_fill: typing.Callable[[], T_Result],
        would_not_reduce_position: typing.Callable[[], T_Result],
        market_is_post_only: typing.Callable[[], T_Result],
        too_many_orders: typing.Callable[[], T_Result],
        fixed_leverage_too_high: typing.Callable[[], T_Result],
        client_order_id_invalid: typing.Callable[[], T_Result],
        cannot_edit_trigger_price_of_trailing_stop: typing.Callable[[], T_Result],
        cannot_edit_limit_price_of_trailing_stop: typing.Callable[[], T_Result],
        would_process_after_specified_time: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SendOrderResponseStatus.PLACED:
            return placed()
        if self is SendOrderResponseStatus.PARTIALLY_FILLED:
            return partially_filled()
        if self is SendOrderResponseStatus.FILLED:
            return filled()
        if self is SendOrderResponseStatus.CANCELLED:
            return cancelled()
        if self is SendOrderResponseStatus.EDITED:
            return edited()
        if self is SendOrderResponseStatus.MARKET_SUSPENDED:
            return market_suspended()
        if self is SendOrderResponseStatus.MARKET_INACTIVE:
            return market_inactive()
        if self is SendOrderResponseStatus.INVALID_PRICE:
            return invalid_price()
        if self is SendOrderResponseStatus.INVALID_SIZE:
            return invalid_size()
        if self is SendOrderResponseStatus.TOO_MANY_SMALL_ORDERS:
            return too_many_small_orders()
        if self is SendOrderResponseStatus.INSUFFICIENT_AVAILABLE_FUNDS:
            return insufficient_available_funds()
        if self is SendOrderResponseStatus.WOULD_CAUSE_LIQUIDATION:
            return would_cause_liquidation()
        if self is SendOrderResponseStatus.CLIENT_ORDER_ID_ALREADY_EXIST:
            return client_order_id_already_exist()
        if self is SendOrderResponseStatus.CLIENT_ORDER_ID_TOO_BIG:
            return client_order_id_too_big()
        if self is SendOrderResponseStatus.MAX_POSITION_VIOLATION:
            return max_position_violation()
        if self is SendOrderResponseStatus.OUTSIDE_PRICE_COLLAR:
            return outside_price_collar()
        if self is SendOrderResponseStatus.WOULD_INCREASE_PRICE_DISLOCATION:
            return would_increase_price_dislocation()
        if self is SendOrderResponseStatus.NOT_FOUND:
            return not_found()
        if self is SendOrderResponseStatus.ORDER_FOR_EDIT_NOT_A_STOP:
            return order_for_edit_not_a_stop()
        if self is SendOrderResponseStatus.ORDER_FOR_EDIT_NOT_FOUND:
            return order_for_edit_not_found()
        if self is SendOrderResponseStatus.POST_WOULD_EXECUTE:
            return post_would_execute()
        if self is SendOrderResponseStatus.IOC_WOULD_NOT_EXECUTE:
            return ioc_would_not_execute()
        if self is SendOrderResponseStatus.SELF_FILL:
            return self_fill()
        if self is SendOrderResponseStatus.WOULD_NOT_REDUCE_POSITION:
            return would_not_reduce_position()
        if self is SendOrderResponseStatus.MARKET_IS_POST_ONLY:
            return market_is_post_only()
        if self is SendOrderResponseStatus.TOO_MANY_ORDERS:
            return too_many_orders()
        if self is SendOrderResponseStatus.FIXED_LEVERAGE_TOO_HIGH:
            return fixed_leverage_too_high()
        if self is SendOrderResponseStatus.CLIENT_ORDER_ID_INVALID:
            return client_order_id_invalid()
        if self is SendOrderResponseStatus.CANNOT_EDIT_TRIGGER_PRICE_OF_TRAILING_STOP:
            return cannot_edit_trigger_price_of_trailing_stop()
        if self is SendOrderResponseStatus.CANNOT_EDIT_LIMIT_PRICE_OF_TRAILING_STOP:
            return cannot_edit_limit_price_of_trailing_stop()
        if self is SendOrderResponseStatus.WOULD_PROCESS_AFTER_SPECIFIED_TIME:
            return would_process_after_specified_time()
