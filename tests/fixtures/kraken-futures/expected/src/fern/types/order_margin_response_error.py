

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OrderMarginResponseError(enum.StrEnum):
    """
    Possible error values related to the order.
    """

    MARKET_SUSPENDED = "MARKET_SUSPENDED"
    MARKET_NOT_FOUND = "MARKET_NOT_FOUND"
    INVALID_PRICE = "INVALID_PRICE"
    INVALID_QUANTITY = "INVALID_QUANTITY"
    SMALL_ORDER_LIMIT_EXCEEDED = "SMALL_ORDER_LIMIT_EXCEEDED"
    INSUFFICIENT_MARGIN = "INSUFFICIENT_MARGIN"
    WOULD_CAUSE_LIQUIDATION = "WOULD_CAUSE_LIQUIDATION"
    CLIENT_ORDER_ID_IN_USE = "CLIENT_ORDER_ID_IN_USE"
    CLIENT_ORDER_ID_TOO_LONG = "CLIENT_ORDER_ID_TOO_LONG"
    MAX_POSITION_EXCEEDED = "MAX_POSITION_EXCEEDED"
    PRICE_COLLAR = "PRICE_COLLAR"
    PRICE_DISLOCATION = "PRICE_DISLOCATION"
    EDIT_HAS_NO_EFFECT = "EDIT_HAS_NO_EFFECT"
    ORDER_FOR_CANCELLATION_NOT_FOUND = "ORDER_FOR_CANCELLATION_NOT_FOUND"
    ORDER_FOR_EDIT_NOT_FOUND = "ORDER_FOR_EDIT_NOT_FOUND"
    ORDER_CANNOT_HAVE_TRIGGER_PRICE = "ORDER_CANNOT_HAVE_TRIGGER_PRICE"
    POST_WOULD_EXECUTE = "POST_WOULD_EXECUTE"
    IOC_WOULD_NOT_EXECUTE = "IOC_WOULD_NOT_EXECUTE"
    WOULD_EXECUTE_SELF = "WOULD_EXECUTE_SELF"
    WOULD_NOT_REDUCE_POSITION = "WOULD_NOT_REDUCE_POSITION"
    REJECTED_AFTER_EXECUTION = "REJECTED_AFTER_EXECUTION"
    MARKET_IS_POST_ONLY = "MARKET_IS_POST_ONLY"
    ORDER_LIMIT_EXCEEDED = "ORDER_LIMIT_EXCEEDED"
    FIXED_LEVERAGE_TOO_HIGH = "FIXED_LEVERAGE_TOO_HIGH"
    CANNOT_EDIT_TRIGGER_PRICE_OF_TRAILING_STOP = "CANNOT_EDIT_TRIGGER_PRICE_OF_TRAILING_STOP"
    CANNOT_EDIT_LIMIT_PRICE_OF_TRAILING_STOP = "CANNOT_EDIT_LIMIT_PRICE_OF_TRAILING_STOP"
    TRAILING_STOP_ORDER_LIMIT_EXCEEDED = "TRAILING_STOP_ORDER_LIMIT_EXCEEDED"
    TRAILING_STOP_PERCENT_DEVIATION_EXCEEDS_MAX_DECIMAL_PLACES = (
        "TRAILING_STOP_PERCENT_DEVIATION_EXCEEDS_MAX_DECIMAL_PLACES"
    )
    TRAILING_STOP_QUOTE_DEVIATION_NOT_MULTIPLE_OF_TICK_SIZE = "TRAILING_STOP_QUOTE_DEVIATION_NOT_MULTIPLE_OF_TICK_SIZE"
    TRAILING_STOP_MAX_DEVIATION_TOO_LARGE = "TRAILING_STOP_MAX_DEVIATION_TOO_LARGE"
    TRAILING_STOP_MAX_DEVIATION_TOO_SMALL = "TRAILING_STOP_MAX_DEVIATION_TOO_SMALL"
    INSUFFICIENT_HEADROOM_AROUND_CURRENT_PRICE_TO_EDIT_TRAILING_STOP = (
        "INSUFFICIENT_HEADROOM_AROUND_CURRENT_PRICE_TO_EDIT_TRAILING_STOP"
    )
    NO_REFERENCE_PRICE_AVAILABLE_FOR_CALCULATING_TRAILING_STOP_TRIGGER_PRICE = (
        "NO_REFERENCE_PRICE_AVAILABLE_FOR_CALCULATING_TRAILING_STOP_TRIGGER_PRICE"
    )
    INSUFFICIENT_CLOSING_MARGIN = "INSUFFICIENT_CLOSING_MARGIN"
    LIMIT_PRICE_SET_AS_ABSOLUTE_AND_RELATIVE = "LIMIT_PRICE_SET_AS_ABSOLUTE_AND_RELATIVE"
    LIMIT_PRICE_OFFSET_VALUE_INVALID = "LIMIT_PRICE_OFFSET_VALUE_INVALID"
    LIMIT_PRICE_OFFSET_UNIT_INVALID = "LIMIT_PRICE_OFFSET_UNIT_INVALID"
    LIMIT_PRICE_OFFSET_MUST_HAVE_VALUE_AND_UNIT = "LIMIT_PRICE_OFFSET_MUST_HAVE_VALUE_AND_UNIT"
    LIMIT_PRICE_OFFSET_QUOTE_CURRENCY_VALUE_MUST_BE_MULTIPLE_OF_TICK_SIZE = (
        "LIMIT_PRICE_OFFSET_QUOTE_CURRENCY_VALUE_MUST_BE_MULTIPLE_OF_TICK_SIZE"
    )
    LIMIT_PRICE_OFFSET_PERCENT_VALUE_TOO_MANY_DECIMAL_PLACES = (
        "LIMIT_PRICE_OFFSET_PERCENT_VALUE_TOO_MANY_DECIMAL_PLACES"
    )
    LIMIT_PRICE_OFFSET_TOO_HIGH = "LIMIT_PRICE_OFFSET_TOO_HIGH"
    LIMIT_PRICE_OFFSET_TOO_LOW = "LIMIT_PRICE_OFFSET_TOO_LOW"

    def visit(
        self,
        market_suspended: typing.Callable[[], T_Result],
        market_not_found: typing.Callable[[], T_Result],
        invalid_price: typing.Callable[[], T_Result],
        invalid_quantity: typing.Callable[[], T_Result],
        small_order_limit_exceeded: typing.Callable[[], T_Result],
        insufficient_margin: typing.Callable[[], T_Result],
        would_cause_liquidation: typing.Callable[[], T_Result],
        client_order_id_in_use: typing.Callable[[], T_Result],
        client_order_id_too_long: typing.Callable[[], T_Result],
        max_position_exceeded: typing.Callable[[], T_Result],
        price_collar: typing.Callable[[], T_Result],
        price_dislocation: typing.Callable[[], T_Result],
        edit_has_no_effect: typing.Callable[[], T_Result],
        order_for_cancellation_not_found: typing.Callable[[], T_Result],
        order_for_edit_not_found: typing.Callable[[], T_Result],
        order_cannot_have_trigger_price: typing.Callable[[], T_Result],
        post_would_execute: typing.Callable[[], T_Result],
        ioc_would_not_execute: typing.Callable[[], T_Result],
        would_execute_self: typing.Callable[[], T_Result],
        would_not_reduce_position: typing.Callable[[], T_Result],
        rejected_after_execution: typing.Callable[[], T_Result],
        market_is_post_only: typing.Callable[[], T_Result],
        order_limit_exceeded: typing.Callable[[], T_Result],
        fixed_leverage_too_high: typing.Callable[[], T_Result],
        cannot_edit_trigger_price_of_trailing_stop: typing.Callable[[], T_Result],
        cannot_edit_limit_price_of_trailing_stop: typing.Callable[[], T_Result],
        trailing_stop_order_limit_exceeded: typing.Callable[[], T_Result],
        trailing_stop_percent_deviation_exceeds_max_decimal_places: typing.Callable[[], T_Result],
        trailing_stop_quote_deviation_not_multiple_of_tick_size: typing.Callable[[], T_Result],
        trailing_stop_max_deviation_too_large: typing.Callable[[], T_Result],
        trailing_stop_max_deviation_too_small: typing.Callable[[], T_Result],
        insufficient_headroom_around_current_price_to_edit_trailing_stop: typing.Callable[[], T_Result],
        no_reference_price_available_for_calculating_trailing_stop_trigger_price: typing.Callable[[], T_Result],
        insufficient_closing_margin: typing.Callable[[], T_Result],
        limit_price_set_as_absolute_and_relative: typing.Callable[[], T_Result],
        limit_price_offset_value_invalid: typing.Callable[[], T_Result],
        limit_price_offset_unit_invalid: typing.Callable[[], T_Result],
        limit_price_offset_must_have_value_and_unit: typing.Callable[[], T_Result],
        limit_price_offset_quote_currency_value_must_be_multiple_of_tick_size: typing.Callable[[], T_Result],
        limit_price_offset_percent_value_too_many_decimal_places: typing.Callable[[], T_Result],
        limit_price_offset_too_high: typing.Callable[[], T_Result],
        limit_price_offset_too_low: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OrderMarginResponseError.MARKET_SUSPENDED:
            return market_suspended()
        if self is OrderMarginResponseError.MARKET_NOT_FOUND:
            return market_not_found()
        if self is OrderMarginResponseError.INVALID_PRICE:
            return invalid_price()
        if self is OrderMarginResponseError.INVALID_QUANTITY:
            return invalid_quantity()
        if self is OrderMarginResponseError.SMALL_ORDER_LIMIT_EXCEEDED:
            return small_order_limit_exceeded()
        if self is OrderMarginResponseError.INSUFFICIENT_MARGIN:
            return insufficient_margin()
        if self is OrderMarginResponseError.WOULD_CAUSE_LIQUIDATION:
            return would_cause_liquidation()
        if self is OrderMarginResponseError.CLIENT_ORDER_ID_IN_USE:
            return client_order_id_in_use()
        if self is OrderMarginResponseError.CLIENT_ORDER_ID_TOO_LONG:
            return client_order_id_too_long()
        if self is OrderMarginResponseError.MAX_POSITION_EXCEEDED:
            return max_position_exceeded()
        if self is OrderMarginResponseError.PRICE_COLLAR:
            return price_collar()
        if self is OrderMarginResponseError.PRICE_DISLOCATION:
            return price_dislocation()
        if self is OrderMarginResponseError.EDIT_HAS_NO_EFFECT:
            return edit_has_no_effect()
        if self is OrderMarginResponseError.ORDER_FOR_CANCELLATION_NOT_FOUND:
            return order_for_cancellation_not_found()
        if self is OrderMarginResponseError.ORDER_FOR_EDIT_NOT_FOUND:
            return order_for_edit_not_found()
        if self is OrderMarginResponseError.ORDER_CANNOT_HAVE_TRIGGER_PRICE:
            return order_cannot_have_trigger_price()
        if self is OrderMarginResponseError.POST_WOULD_EXECUTE:
            return post_would_execute()
        if self is OrderMarginResponseError.IOC_WOULD_NOT_EXECUTE:
            return ioc_would_not_execute()
        if self is OrderMarginResponseError.WOULD_EXECUTE_SELF:
            return would_execute_self()
        if self is OrderMarginResponseError.WOULD_NOT_REDUCE_POSITION:
            return would_not_reduce_position()
        if self is OrderMarginResponseError.REJECTED_AFTER_EXECUTION:
            return rejected_after_execution()
        if self is OrderMarginResponseError.MARKET_IS_POST_ONLY:
            return market_is_post_only()
        if self is OrderMarginResponseError.ORDER_LIMIT_EXCEEDED:
            return order_limit_exceeded()
        if self is OrderMarginResponseError.FIXED_LEVERAGE_TOO_HIGH:
            return fixed_leverage_too_high()
        if self is OrderMarginResponseError.CANNOT_EDIT_TRIGGER_PRICE_OF_TRAILING_STOP:
            return cannot_edit_trigger_price_of_trailing_stop()
        if self is OrderMarginResponseError.CANNOT_EDIT_LIMIT_PRICE_OF_TRAILING_STOP:
            return cannot_edit_limit_price_of_trailing_stop()
        if self is OrderMarginResponseError.TRAILING_STOP_ORDER_LIMIT_EXCEEDED:
            return trailing_stop_order_limit_exceeded()
        if self is OrderMarginResponseError.TRAILING_STOP_PERCENT_DEVIATION_EXCEEDS_MAX_DECIMAL_PLACES:
            return trailing_stop_percent_deviation_exceeds_max_decimal_places()
        if self is OrderMarginResponseError.TRAILING_STOP_QUOTE_DEVIATION_NOT_MULTIPLE_OF_TICK_SIZE:
            return trailing_stop_quote_deviation_not_multiple_of_tick_size()
        if self is OrderMarginResponseError.TRAILING_STOP_MAX_DEVIATION_TOO_LARGE:
            return trailing_stop_max_deviation_too_large()
        if self is OrderMarginResponseError.TRAILING_STOP_MAX_DEVIATION_TOO_SMALL:
            return trailing_stop_max_deviation_too_small()
        if self is OrderMarginResponseError.INSUFFICIENT_HEADROOM_AROUND_CURRENT_PRICE_TO_EDIT_TRAILING_STOP:
            return insufficient_headroom_around_current_price_to_edit_trailing_stop()
        if self is OrderMarginResponseError.NO_REFERENCE_PRICE_AVAILABLE_FOR_CALCULATING_TRAILING_STOP_TRIGGER_PRICE:
            return no_reference_price_available_for_calculating_trailing_stop_trigger_price()
        if self is OrderMarginResponseError.INSUFFICIENT_CLOSING_MARGIN:
            return insufficient_closing_margin()
        if self is OrderMarginResponseError.LIMIT_PRICE_SET_AS_ABSOLUTE_AND_RELATIVE:
            return limit_price_set_as_absolute_and_relative()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_VALUE_INVALID:
            return limit_price_offset_value_invalid()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_UNIT_INVALID:
            return limit_price_offset_unit_invalid()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_MUST_HAVE_VALUE_AND_UNIT:
            return limit_price_offset_must_have_value_and_unit()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_QUOTE_CURRENCY_VALUE_MUST_BE_MULTIPLE_OF_TICK_SIZE:
            return limit_price_offset_quote_currency_value_must_be_multiple_of_tick_size()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_PERCENT_VALUE_TOO_MANY_DECIMAL_PLACES:
            return limit_price_offset_percent_value_too_many_decimal_places()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_TOO_HIGH:
            return limit_price_offset_too_high()
        if self is OrderMarginResponseError.LIMIT_PRICE_OFFSET_TOO_LOW:
            return limit_price_offset_too_low()
