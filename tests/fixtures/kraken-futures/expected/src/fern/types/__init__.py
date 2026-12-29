



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .accounts import Accounts
    from .accounts_response import AccountsResponse
    from .analytics_cvd_data import AnalyticsCvdData
    from .analytics_future_data import AnalyticsFutureData
    from .analytics_liquidity_pool import AnalyticsLiquidityPool
    from .analytics_top_trader import AnalyticsTopTrader
    from .batch_order import BatchOrder
    from .batch_order_cancel import BatchOrderCancel
    from .batch_order_edit import BatchOrderEdit
    from .batch_order_edit_trailing_stop_deviation_unit import BatchOrderEditTrailingStopDeviationUnit
    from .batch_order_item import BatchOrderItem, BatchOrderItem_Cancel, BatchOrderItem_Edit, BatchOrderItem_Send
    from .batch_order_response import BatchOrderResponse
    from .batch_order_send import BatchOrderSend
    from .batch_order_send_order_type import BatchOrderSendOrderType
    from .batch_order_send_side import BatchOrderSendSide
    from .batch_order_send_trailing_stop_deviation_unit import BatchOrderSendTrailingStopDeviationUnit
    from .batch_order_send_trigger_signal import BatchOrderSendTriggerSignal
    from .batch_status_object import BatchStatusObject
    from .batch_status_object_order_events_item import BatchStatusObjectOrderEventsItem
    from .batch_status_object_status import BatchStatusObjectStatus
    from .cancel_event import CancelEvent
    from .cancel_event_type import CancelEventType
    from .cancel_order_response import CancelOrderResponse
    from .cancel_response import CancelResponse
    from .cancel_response_cancel_status import CancelResponseCancelStatus
    from .cancel_response_result import CancelResponseResult
    from .cancel_response_status import CancelResponseStatus
    from .cancel_status import CancelStatus
    from .cancel_status_cancelled_orders_item import CancelStatusCancelledOrdersItem
    from .cancel_status_order_events_item import CancelStatusOrderEventsItem
    from .cancel_status_order_events_item_type import CancelStatusOrderEventsItemType
    from .cancel_status_status import CancelStatusStatus
    from .candle import Candle
    from .candles import Candles
    from .cash import Cash
    from .cash_type import CashType
    from .currencies import Currencies
    from .dead_man_switch_response import DeadManSwitchResponse
    from .dead_man_switch_response_result import DeadManSwitchResponseResult
    from .dead_man_switch_response_status import DeadManSwitchResponseStatus
    from .edit_event import EditEvent
    from .edit_event_type import EditEventType
    from .edit_order_response import EditOrderResponse
    from .edit_order_response_result import EditOrderResponseResult
    from .error_response import ErrorResponse
    from .error_response_error import ErrorResponseError
    from .execute_event import ExecuteEvent
    from .execute_event_type import ExecuteEventType
    from .execution_data import ExecutionData
    from .execution_event import ExecutionEvent
    from .execution_event_execution import ExecutionEventExecution
    from .execution_response import ExecutionResponse
    from .execution_response_elements_item import ExecutionResponseElementsItem
    from .fee_response import FeeResponse
    from .fee_schedule_items import FeeScheduleItems
    from .fee_tier import FeeTier
    from .fee_volume_response import FeeVolumeResponse
    from .fills import Fills
    from .fills_fill_type import FillsFillType
    from .fills_side import FillsSide
    from .flex_currency_summary import FlexCurrencySummary
    from .flex_currency_summary_type import FlexCurrencySummaryType
    from .futures_accounts import FuturesAccounts
    from .general_response import GeneralResponse
    from .history_items import HistoryItems
    from .history_items_type import HistoryItemsType
    from .holding_accounts import HoldingAccounts
    from .instrument_items import InstrumentItems
    from .instrument_status_items import InstrumentStatusItems
    from .instrument_status_items_price_dislocation_direction import InstrumentStatusItemsPriceDislocationDirection
    from .instrument_status_response import InstrumentStatusResponse
    from .instruments_response import InstrumentsResponse
    from .leverage_pref import LeveragePref
    from .logs import Logs
    from .logs_info import LogsInfo
    from .maker_taker_order import MakerTakerOrder
    from .maker_taker_order_data import MakerTakerOrderData
    from .maker_taker_order_direction import MakerTakerOrderDirection
    from .maker_taker_order_order_type import MakerTakerOrderOrderType
    from .margin_account import MarginAccount
    from .margin_account_auxiliary import MarginAccountAuxiliary
    from .margin_account_margin_requirements import MarginAccountMarginRequirements
    from .margin_account_trigger_estimates import MarginAccountTriggerEstimates
    from .margin_account_type import MarginAccountType
    from .max_order_response import MaxOrderResponse
    from .max_order_response_result import MaxOrderResponseResult
    from .mod1 import Mod1
    from .mod1mod1 import Mod1Mod1
    from .mod1mod2 import Mod1Mod2
    from .mod1ohlc import Mod1Ohlc
    from .notification import Notification
    from .notification_priority import NotificationPriority
    from .notification_type import NotificationType
    from .open_order_response import OpenOrderResponse
    from .open_order_response_result import OpenOrderResponseResult
    from .open_positions import OpenPositions
    from .open_positions_response import OpenPositionsResponse
    from .open_positions_side import OpenPositionsSide
    from .order import Order
    from .order_book_data import OrderBookData
    from .order_book_data_ask import OrderBookDataAsk
    from .order_book_data_bid import OrderBookDataBid
    from .order_book_items import OrderBookItems
    from .order_book_liquidity_data import OrderBookLiquidityData
    from .order_book_matrics import OrderBookMatrics
    from .order_book_slippage_data import OrderBookSlippageData
    from .order_book_spread_data import OrderBookSpreadData
    from .order_margin_response import OrderMarginResponse
    from .order_margin_response_error import OrderMarginResponseError
    from .order_margin_response_result import OrderMarginResponseResult
    from .order_response import OrderResponse
    from .order_side import OrderSide
    from .order_type import OrderType
    from .orderbook_response import OrderbookResponse
    from .participants import Participants
    from .participants_time_frame import ParticipantsTimeFrame
    from .place_event import PlaceEvent
    from .place_event_type import PlaceEventType
    from .place_trigger_event import PlaceTriggerEvent
    from .place_trigger_event_type import PlaceTriggerEventType
    from .pool_error import PoolError
    from .pool_result import PoolResult
    from .pool_result_data import PoolResultData
    from .pool_statistics import PoolStatistics
    from .position import Position
    from .position_response import PositionResponse
    from .positions import Positions
    from .preference import Preference
    from .rates import Rates
    from .reject_event import RejectEvent
    from .reject_event_reason import RejectEventReason
    from .retail_margin import RetailMargin
    from .send_order_response import SendOrderResponse
    from .send_order_response_result import SendOrderResponseResult
    from .send_order_response_send_status import SendOrderResponseSendStatus
    from .send_order_response_status import SendOrderResponseStatus
    from .sub_accounts_array import SubAccountsArray
    from .subaccounts_response import SubaccountsResponse
    from .subaccounts_response_result import SubaccountsResponseResult
    from .success_response import SuccessResponse
    from .tickers_items import TickersItems
    from .tickers_response import TickersResponse
    from .tradeable_response import TradeableResponse
    from .tradeable_response_price_dislocation_direction import TradeableResponsePriceDislocationDirection
_dynamic_imports: typing.Dict[str, str] = {
    "Accounts": ".accounts",
    "AccountsResponse": ".accounts_response",
    "AnalyticsCvdData": ".analytics_cvd_data",
    "AnalyticsFutureData": ".analytics_future_data",
    "AnalyticsLiquidityPool": ".analytics_liquidity_pool",
    "AnalyticsTopTrader": ".analytics_top_trader",
    "BatchOrder": ".batch_order",
    "BatchOrderCancel": ".batch_order_cancel",
    "BatchOrderEdit": ".batch_order_edit",
    "BatchOrderEditTrailingStopDeviationUnit": ".batch_order_edit_trailing_stop_deviation_unit",
    "BatchOrderItem": ".batch_order_item",
    "BatchOrderItem_Cancel": ".batch_order_item",
    "BatchOrderItem_Edit": ".batch_order_item",
    "BatchOrderItem_Send": ".batch_order_item",
    "BatchOrderResponse": ".batch_order_response",
    "BatchOrderSend": ".batch_order_send",
    "BatchOrderSendOrderType": ".batch_order_send_order_type",
    "BatchOrderSendSide": ".batch_order_send_side",
    "BatchOrderSendTrailingStopDeviationUnit": ".batch_order_send_trailing_stop_deviation_unit",
    "BatchOrderSendTriggerSignal": ".batch_order_send_trigger_signal",
    "BatchStatusObject": ".batch_status_object",
    "BatchStatusObjectOrderEventsItem": ".batch_status_object_order_events_item",
    "BatchStatusObjectStatus": ".batch_status_object_status",
    "CancelEvent": ".cancel_event",
    "CancelEventType": ".cancel_event_type",
    "CancelOrderResponse": ".cancel_order_response",
    "CancelResponse": ".cancel_response",
    "CancelResponseCancelStatus": ".cancel_response_cancel_status",
    "CancelResponseResult": ".cancel_response_result",
    "CancelResponseStatus": ".cancel_response_status",
    "CancelStatus": ".cancel_status",
    "CancelStatusCancelledOrdersItem": ".cancel_status_cancelled_orders_item",
    "CancelStatusOrderEventsItem": ".cancel_status_order_events_item",
    "CancelStatusOrderEventsItemType": ".cancel_status_order_events_item_type",
    "CancelStatusStatus": ".cancel_status_status",
    "Candle": ".candle",
    "Candles": ".candles",
    "Cash": ".cash",
    "CashType": ".cash_type",
    "Currencies": ".currencies",
    "DeadManSwitchResponse": ".dead_man_switch_response",
    "DeadManSwitchResponseResult": ".dead_man_switch_response_result",
    "DeadManSwitchResponseStatus": ".dead_man_switch_response_status",
    "EditEvent": ".edit_event",
    "EditEventType": ".edit_event_type",
    "EditOrderResponse": ".edit_order_response",
    "EditOrderResponseResult": ".edit_order_response_result",
    "ErrorResponse": ".error_response",
    "ErrorResponseError": ".error_response_error",
    "ExecuteEvent": ".execute_event",
    "ExecuteEventType": ".execute_event_type",
    "ExecutionData": ".execution_data",
    "ExecutionEvent": ".execution_event",
    "ExecutionEventExecution": ".execution_event_execution",
    "ExecutionResponse": ".execution_response",
    "ExecutionResponseElementsItem": ".execution_response_elements_item",
    "FeeResponse": ".fee_response",
    "FeeScheduleItems": ".fee_schedule_items",
    "FeeTier": ".fee_tier",
    "FeeVolumeResponse": ".fee_volume_response",
    "Fills": ".fills",
    "FillsFillType": ".fills_fill_type",
    "FillsSide": ".fills_side",
    "FlexCurrencySummary": ".flex_currency_summary",
    "FlexCurrencySummaryType": ".flex_currency_summary_type",
    "FuturesAccounts": ".futures_accounts",
    "GeneralResponse": ".general_response",
    "HistoryItems": ".history_items",
    "HistoryItemsType": ".history_items_type",
    "HoldingAccounts": ".holding_accounts",
    "InstrumentItems": ".instrument_items",
    "InstrumentStatusItems": ".instrument_status_items",
    "InstrumentStatusItemsPriceDislocationDirection": ".instrument_status_items_price_dislocation_direction",
    "InstrumentStatusResponse": ".instrument_status_response",
    "InstrumentsResponse": ".instruments_response",
    "LeveragePref": ".leverage_pref",
    "Logs": ".logs",
    "LogsInfo": ".logs_info",
    "MakerTakerOrder": ".maker_taker_order",
    "MakerTakerOrderData": ".maker_taker_order_data",
    "MakerTakerOrderDirection": ".maker_taker_order_direction",
    "MakerTakerOrderOrderType": ".maker_taker_order_order_type",
    "MarginAccount": ".margin_account",
    "MarginAccountAuxiliary": ".margin_account_auxiliary",
    "MarginAccountMarginRequirements": ".margin_account_margin_requirements",
    "MarginAccountTriggerEstimates": ".margin_account_trigger_estimates",
    "MarginAccountType": ".margin_account_type",
    "MaxOrderResponse": ".max_order_response",
    "MaxOrderResponseResult": ".max_order_response_result",
    "Mod1": ".mod1",
    "Mod1Mod1": ".mod1mod1",
    "Mod1Mod2": ".mod1mod2",
    "Mod1Ohlc": ".mod1ohlc",
    "Notification": ".notification",
    "NotificationPriority": ".notification_priority",
    "NotificationType": ".notification_type",
    "OpenOrderResponse": ".open_order_response",
    "OpenOrderResponseResult": ".open_order_response_result",
    "OpenPositions": ".open_positions",
    "OpenPositionsResponse": ".open_positions_response",
    "OpenPositionsSide": ".open_positions_side",
    "Order": ".order",
    "OrderBookData": ".order_book_data",
    "OrderBookDataAsk": ".order_book_data_ask",
    "OrderBookDataBid": ".order_book_data_bid",
    "OrderBookItems": ".order_book_items",
    "OrderBookLiquidityData": ".order_book_liquidity_data",
    "OrderBookMatrics": ".order_book_matrics",
    "OrderBookSlippageData": ".order_book_slippage_data",
    "OrderBookSpreadData": ".order_book_spread_data",
    "OrderMarginResponse": ".order_margin_response",
    "OrderMarginResponseError": ".order_margin_response_error",
    "OrderMarginResponseResult": ".order_margin_response_result",
    "OrderResponse": ".order_response",
    "OrderSide": ".order_side",
    "OrderType": ".order_type",
    "OrderbookResponse": ".orderbook_response",
    "Participants": ".participants",
    "ParticipantsTimeFrame": ".participants_time_frame",
    "PlaceEvent": ".place_event",
    "PlaceEventType": ".place_event_type",
    "PlaceTriggerEvent": ".place_trigger_event",
    "PlaceTriggerEventType": ".place_trigger_event_type",
    "PoolError": ".pool_error",
    "PoolResult": ".pool_result",
    "PoolResultData": ".pool_result_data",
    "PoolStatistics": ".pool_statistics",
    "Position": ".position",
    "PositionResponse": ".position_response",
    "Positions": ".positions",
    "Preference": ".preference",
    "Rates": ".rates",
    "RejectEvent": ".reject_event",
    "RejectEventReason": ".reject_event_reason",
    "RetailMargin": ".retail_margin",
    "SendOrderResponse": ".send_order_response",
    "SendOrderResponseResult": ".send_order_response_result",
    "SendOrderResponseSendStatus": ".send_order_response_send_status",
    "SendOrderResponseStatus": ".send_order_response_status",
    "SubAccountsArray": ".sub_accounts_array",
    "SubaccountsResponse": ".subaccounts_response",
    "SubaccountsResponseResult": ".subaccounts_response_result",
    "SuccessResponse": ".success_response",
    "TickersItems": ".tickers_items",
    "TickersResponse": ".tickers_response",
    "TradeableResponse": ".tradeable_response",
    "TradeableResponsePriceDislocationDirection": ".tradeable_response_price_dislocation_direction",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Accounts",
    "AccountsResponse",
    "AnalyticsCvdData",
    "AnalyticsFutureData",
    "AnalyticsLiquidityPool",
    "AnalyticsTopTrader",
    "BatchOrder",
    "BatchOrderCancel",
    "BatchOrderEdit",
    "BatchOrderEditTrailingStopDeviationUnit",
    "BatchOrderItem",
    "BatchOrderItem_Cancel",
    "BatchOrderItem_Edit",
    "BatchOrderItem_Send",
    "BatchOrderResponse",
    "BatchOrderSend",
    "BatchOrderSendOrderType",
    "BatchOrderSendSide",
    "BatchOrderSendTrailingStopDeviationUnit",
    "BatchOrderSendTriggerSignal",
    "BatchStatusObject",
    "BatchStatusObjectOrderEventsItem",
    "BatchStatusObjectStatus",
    "CancelEvent",
    "CancelEventType",
    "CancelOrderResponse",
    "CancelResponse",
    "CancelResponseCancelStatus",
    "CancelResponseResult",
    "CancelResponseStatus",
    "CancelStatus",
    "CancelStatusCancelledOrdersItem",
    "CancelStatusOrderEventsItem",
    "CancelStatusOrderEventsItemType",
    "CancelStatusStatus",
    "Candle",
    "Candles",
    "Cash",
    "CashType",
    "Currencies",
    "DeadManSwitchResponse",
    "DeadManSwitchResponseResult",
    "DeadManSwitchResponseStatus",
    "EditEvent",
    "EditEventType",
    "EditOrderResponse",
    "EditOrderResponseResult",
    "ErrorResponse",
    "ErrorResponseError",
    "ExecuteEvent",
    "ExecuteEventType",
    "ExecutionData",
    "ExecutionEvent",
    "ExecutionEventExecution",
    "ExecutionResponse",
    "ExecutionResponseElementsItem",
    "FeeResponse",
    "FeeScheduleItems",
    "FeeTier",
    "FeeVolumeResponse",
    "Fills",
    "FillsFillType",
    "FillsSide",
    "FlexCurrencySummary",
    "FlexCurrencySummaryType",
    "FuturesAccounts",
    "GeneralResponse",
    "HistoryItems",
    "HistoryItemsType",
    "HoldingAccounts",
    "InstrumentItems",
    "InstrumentStatusItems",
    "InstrumentStatusItemsPriceDislocationDirection",
    "InstrumentStatusResponse",
    "InstrumentsResponse",
    "LeveragePref",
    "Logs",
    "LogsInfo",
    "MakerTakerOrder",
    "MakerTakerOrderData",
    "MakerTakerOrderDirection",
    "MakerTakerOrderOrderType",
    "MarginAccount",
    "MarginAccountAuxiliary",
    "MarginAccountMarginRequirements",
    "MarginAccountTriggerEstimates",
    "MarginAccountType",
    "MaxOrderResponse",
    "MaxOrderResponseResult",
    "Mod1",
    "Mod1Mod1",
    "Mod1Mod2",
    "Mod1Ohlc",
    "Notification",
    "NotificationPriority",
    "NotificationType",
    "OpenOrderResponse",
    "OpenOrderResponseResult",
    "OpenPositions",
    "OpenPositionsResponse",
    "OpenPositionsSide",
    "Order",
    "OrderBookData",
    "OrderBookDataAsk",
    "OrderBookDataBid",
    "OrderBookItems",
    "OrderBookLiquidityData",
    "OrderBookMatrics",
    "OrderBookSlippageData",
    "OrderBookSpreadData",
    "OrderMarginResponse",
    "OrderMarginResponseError",
    "OrderMarginResponseResult",
    "OrderResponse",
    "OrderSide",
    "OrderType",
    "OrderbookResponse",
    "Participants",
    "ParticipantsTimeFrame",
    "PlaceEvent",
    "PlaceEventType",
    "PlaceTriggerEvent",
    "PlaceTriggerEventType",
    "PoolError",
    "PoolResult",
    "PoolResultData",
    "PoolStatistics",
    "Position",
    "PositionResponse",
    "Positions",
    "Preference",
    "Rates",
    "RejectEvent",
    "RejectEventReason",
    "RetailMargin",
    "SendOrderResponse",
    "SendOrderResponseResult",
    "SendOrderResponseSendStatus",
    "SendOrderResponseStatus",
    "SubAccountsArray",
    "SubaccountsResponse",
    "SubaccountsResponseResult",
    "SuccessResponse",
    "TickersItems",
    "TickersResponse",
    "TradeableResponse",
    "TradeableResponsePriceDislocationDirection",
]
