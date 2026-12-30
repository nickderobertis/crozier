

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.accounts_response import AccountsResponse
from ..types.batch_order_response import BatchOrderResponse
from ..types.cancel_order_response import CancelOrderResponse
from ..types.cancel_response import CancelResponse
from ..types.dead_man_switch_response import DeadManSwitchResponse
from ..types.edit_order_response import EditOrderResponse
from ..types.fee_response import FeeResponse
from ..types.fee_volume_response import FeeVolumeResponse
from ..types.general_response import GeneralResponse
from ..types.instrument_status_response import InstrumentStatusResponse
from ..types.instruments_response import InstrumentsResponse
from ..types.max_order_response import MaxOrderResponse
from ..types.open_order_response import OpenOrderResponse
from ..types.open_positions_response import OpenPositionsResponse
from ..types.order_margin_response import OrderMarginResponse
from ..types.order_response import OrderResponse
from ..types.orderbook_response import OrderbookResponse
from ..types.position_response import PositionResponse
from ..types.send_order_response import SendOrderResponse
from ..types.subaccounts_response import SubaccountsResponse
from ..types.success_response import SuccessResponse
from ..types.tickers_items import TickersItems
from ..types.tickers_response import TickersResponse
from ..types.tradeable_response import TradeableResponse
from .raw_client import AsyncRawTradingClient, RawTradingClient
from .types.edit_order_trailing_stop_deviation_unit import EditOrderTrailingStopDeviationUnit
from .types.get_derivatives_api_v3assignmentprogram_current_response import (
    GetDerivativesApiV3AssignmentprogramCurrentResponse,
)
from .types.get_derivatives_api_v3assignmentprogram_history_response import (
    GetDerivativesApiV3AssignmentprogramHistoryResponse,
)
from .types.get_derivatives_api_v3fills_response import GetDerivativesApiV3FillsResponse
from .types.get_derivatives_api_v3historicalfundingrates_response import (
    GetDerivativesApiV3HistoricalfundingratesResponse,
)
from .types.get_derivatives_api_v3initialmargin_maxordersize_request_order_type import (
    GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
)
from .types.get_derivatives_api_v3initialmargin_request_order_type import (
    GetDerivativesApiV3InitialmarginRequestOrderType,
)
from .types.get_derivatives_api_v3initialmargin_request_side import GetDerivativesApiV3InitialmarginRequestSide
from .types.get_derivatives_api_v3leveragepreferences_response import GetDerivativesApiV3LeveragepreferencesResponse
from .types.get_derivatives_api_v3notifications_response import GetDerivativesApiV3NotificationsResponse
from .types.get_derivatives_api_v3pnlpreferences_response import GetDerivativesApiV3PnlpreferencesResponse
from .types.get_derivatives_api_v3self_trade_strategy_response import GetDerivativesApiV3SelfTradeStrategyResponse
from .types.post_derivatives_api_v3assignmentprogram_add_response import (
    PostDerivativesApiV3AssignmentprogramAddResponse,
)
from .types.post_derivatives_api_v3assignmentprogram_delete_response import (
    PostDerivativesApiV3AssignmentprogramDeleteResponse,
)
from .types.put_derivatives_api_v3self_trade_strategy_request_startegy import (
    PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
)
from .types.put_derivatives_api_v3self_trade_strategy_response import PutDerivativesApiV3SelfTradeStrategyResponse
from .types.send_order_request_limit_price_offset_unit import SendOrderRequestLimitPriceOffsetUnit
from .types.send_order_request_order_type import SendOrderRequestOrderType
from .types.send_order_request_side import SendOrderRequestSide
from .types.send_order_request_trailing_stop_deviation_unit import SendOrderRequestTrailingStopDeviationUnit
from .types.send_order_request_trigger_signal import SendOrderRequestTriggerSignal


OMIT = typing.cast(typing.Any, ...)


class TradingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTradingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTradingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTradingClient
        """
        return self._raw_client

    def get_trade_history_market_data(
        self,
        *,
        symbol: typing.Optional[str] = None,
        last_time: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        This endpoint returns the most recent 100 trades prior to the specified lastTime value up to past 7 days or recent trading engine restart (whichever is sooner).<br>If no lastTime specified, it will return 100 most recent trades.

        Parameters
        ----------
        symbol : typing.Optional[str]

        last_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_trade_history_market_data(
            symbol="The symbol of the Futures",
            last_time="Returns the last 100 trades from the specified lastTime value.",
        )
        """
        _response = self._raw_client.get_trade_history_market_data(
            symbol=symbol, last_time=last_time, request_options=request_options
        )
        return _response.data

    def get_orderbook_market_data(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrderbookResponse:
        """
        This endpoint returns the entire non-cumulative order book of currently listed Futures contracts.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderbookResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_orderbook_market_data(
            symbol="The symbol of the Futures",
        )
        """
        _response = self._raw_client.get_orderbook_market_data(symbol=symbol, request_options=request_options)
        return _response.data

    def get_tickers_market_data(self, *, request_options: typing.Optional[RequestOptions] = None) -> TickersResponse:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TickersResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_tickers_market_data()
        """
        _response = self._raw_client.get_tickers_market_data(request_options=request_options)
        return _response.data

    def get_tickers_by_symbol_market_data(
        self, symbol: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TickersItems:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TickersItems
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_tickers_by_symbol_market_data(
            symbol="symbol",
        )
        """
        _response = self._raw_client.get_tickers_by_symbol_market_data(symbol, request_options=request_options)
        return _response.data

    def get_instrument_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstrumentsResponse:
        """
        This endpoint returns specifications for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstrumentsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_instrument_instrument_details()
        """
        _response = self._raw_client.get_instrument_instrument_details(request_options=request_options)
        return _response.data

    def get_instrument_status_list_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstrumentStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstrumentStatusResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_instrument_status_list_instrument_details()
        """
        _response = self._raw_client.get_instrument_status_list_instrument_details(request_options=request_options)
        return _response.data

    def get_instrument_status_instrument_details(
        self, tradeable: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TradeableResponse:
        """
        Parameters
        ----------
        tradeable : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TradeableResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_instrument_status_instrument_details(
            tradeable="tradeable",
        )
        """
        _response = self._raw_client.get_instrument_status_instrument_details(
            tradeable, request_options=request_options
        )
        return _response.data

    def get_fee_schedules_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeeResponse:
        """
        This endpoint lists all fee schedules.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeeResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_fee_schedules_fee_schedules()
        """
        _response = self._raw_client.get_fee_schedules_fee_schedules(request_options=request_options)
        return _response.data

    def get_fee_schedules_volumes_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeeVolumeResponse:
        """
        Returns your fee schedule volumes for each fee schedule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeeVolumeResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_fee_schedules_volumes_fee_schedules()
        """
        _response = self._raw_client.get_fee_schedules_volumes_fee_schedules(request_options=request_options)
        return _response.data

    def get_wallets_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountsResponse:
        """
        This endpoint returns key information relating to all your accounts which may either be cash accounts or margin accounts. This includes digital asset balances, instrument balances, margin requirements, margin trigger estimates and auxiliary information such as available funds, PnL of open positions and portfolio value.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_wallets_account_information()
        """
        _response = self._raw_client.get_wallets_account_information(request_options=request_options)
        return _response.data

    def get_open_positions_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenPositionsResponse:
        """
        This endpoint returns the size and average entry price of all open positions in Futures contracts. This includes Futures contracts that have matured but have not yet been settled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenPositionsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_open_positions_account_information()
        """
        _response = self._raw_client.get_open_positions_account_information(request_options=request_options)
        return _response.data

    def get_position_percentile_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PositionResponse:
        """
        This endpoint returns the percentile of the open position in case of unwinding.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PositionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_position_percentile_account_information()
        """
        _response = self._raw_client.get_position_percentile_account_information(request_options=request_options)
        return _response.data

    def batch_order_management_order_management(
        self,
        *,
        process_before: typing.Optional[str] = OMIT,
        json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchOrderResponse:
        """
        This endpoint allows sending limit or stop order(s) and/or cancelling open order(s) and/or editing open order(s) for a currently listed Futures contract in batch.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.

        Parameters
        ----------
        process_before : typing.Optional[str]
            The time before which the request should be processed, otherwise it is rejected.

        json : typing.Optional[str]
            This parameter is required to be encoded as a JSON string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.batch_order_management_order_management()
        """
        _response = self._raw_client.batch_order_management_order_management(
            process_before=process_before, json=json, request_options=request_options
        )
        return _response.data

    def batch_order_cancel_order_management(
        self, *, symbol: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelOrderResponse:
        """
        This endpoint allows cancelling orders which are associated with a future's contract or a margin account. If no arguments are specified all open orders will be cancelled.

        Parameters
        ----------
        symbol : typing.Optional[str]
            A futures product to cancel all open orders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.batch_order_cancel_order_management()
        """
        _response = self._raw_client.batch_order_cancel_order_management(symbol=symbol, request_options=request_options)
        return _response.data

    def dead_mans_switch_order_management(
        self, *, timeout: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> DeadManSwitchResponse:
        """
        This endpoint provides a Dead Man's Switch mechanism to protect the user from network malfunctions. The user can send a request with a timeout in seconds which will trigger a countdown timer that will cancel all user orders when timeout expires. The user has to keep sending request to push back the timeout expiration or they can deactivate the mechanism by specifying a timeout of zero (0).<br>The recommended mechanism usage is making a call every 15 to 20 seconds and provide a timeout of 60 seconds. This allows the user to keep the orders in place on a brief network failure, while keeping them safe in case of a network breakdown.

        Parameters
        ----------
        timeout : typing.Optional[str]
            The timeout specified in seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeadManSwitchResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.dead_mans_switch_order_management()
        """
        _response = self._raw_client.dead_mans_switch_order_management(timeout=timeout, request_options=request_options)
        return _response.data

    def cancel_order_order_management(
        self,
        *,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        process_before: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CancelResponse:
        """
        This endpoint allows cancelling an open order for a Futures contract.

        Parameters
        ----------
        order_id : typing.Optional[str]
            The unique identifier of the order to be cancelled.

        cli_ord_id : typing.Optional[str]
            The client unique identifier of the order to be cancelled.

        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.cancel_order_order_management()
        """
        _response = self._raw_client.cancel_order_order_management(
            order_id=order_id, cli_ord_id=cli_ord_id, process_before=process_before, request_options=request_options
        )
        return _response.data

    def edit_order_order_management(
        self,
        *,
        process_before: typing.Optional[dt.datetime] = OMIT,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        size: typing.Optional[float] = OMIT,
        limit_price: typing.Optional[float] = OMIT,
        stop_price: typing.Optional[float] = OMIT,
        trailing_stop_max_deviation: typing.Optional[float] = OMIT,
        trailing_stop_deviation_unit: typing.Optional[EditOrderTrailingStopDeviationUnit] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EditOrderResponse:
        """
        This endpoint allows editing an existing order for a currently listed Futures contract.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.

        Parameters
        ----------
        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected.

        order_id : typing.Optional[str]
            ID of the order you wish to edit. Required if `cliOrdId` is not included.

        cli_ord_id : typing.Optional[str]
            The order identity specified by the user. It must be globally unique. Required if `orderId` is not included.

        size : typing.Optional[float]
            The size associated with the order.

        limit_price : typing.Optional[float]
            The limit price associated with the order. Must not exceed the tick size of the contract.

        stop_price : typing.Optional[float]
            The stop price associated with a stop order. Required if the old `orderType` is stp. Must not exceed the tick size of the contract. For stp orders, `limitPrice` is also required and denotes the worst price at which the stp order can get filled.

        trailing_stop_max_deviation : typing.Optional[float]
            Maximum value of 50%, minimum value of 0.1% for 'PERCENT' `maxDeviationUnit`. Relevant only for trailing stop orders.

        trailing_stop_deviation_unit : typing.Optional[EditOrderTrailingStopDeviationUnit]
            Defines how the trailing trigger price is calculated from the requested trigger signal. Relevant only for trailing stop orders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EditOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.edit_order_order_management()
        """
        _response = self._raw_client.edit_order_order_management(
            process_before=process_before,
            order_id=order_id,
            cli_ord_id=cli_ord_id,
            size=size,
            limit_price=limit_price,
            stop_price=stop_price,
            trailing_stop_max_deviation=trailing_stop_max_deviation,
            trailing_stop_deviation_unit=trailing_stop_deviation_unit,
            request_options=request_options,
        )
        return _response.data

    def open_order_order_management(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenOrderResponse:
        """
        This endpoint returns information on all open orders for all Futures contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.open_order_order_management()
        """
        _response = self._raw_client.open_order_order_management(request_options=request_options)
        return _response.data

    def send_order_order_management(
        self,
        *,
        process_before: typing.Optional[dt.datetime] = OMIT,
        order_type: typing.Optional[SendOrderRequestOrderType] = OMIT,
        symbol: typing.Optional[str] = OMIT,
        side: typing.Optional[SendOrderRequestSide] = OMIT,
        size: typing.Optional[float] = OMIT,
        limit_price: typing.Optional[float] = OMIT,
        stop_price: typing.Optional[float] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        trigger_signal: typing.Optional[SendOrderRequestTriggerSignal] = OMIT,
        reduce_only: typing.Optional[bool] = OMIT,
        trailing_stop_max_deviation: typing.Optional[float] = OMIT,
        trailing_stop_deviation_unit: typing.Optional[SendOrderRequestTrailingStopDeviationUnit] = OMIT,
        limit_price_offset_value: typing.Optional[float] = OMIT,
        limit_price_offset_unit: typing.Optional[SendOrderRequestLimitPriceOffsetUnit] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendOrderResponse:
        """
        This endpoint allows sending a limit, stop, take profit or immediate-or-cancel order for a currently listed Futures contract.

        Parameters
        ----------
        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected.

        order_type : typing.Optional[SendOrderRequestOrderType]
            The type of order.

        symbol : typing.Optional[str]
            The symbol of the Futures.

        side : typing.Optional[SendOrderRequestSide]
            The direction of the order.

        size : typing.Optional[float]
            The size associated with the order. Note that different Futures have different contract sizes.

        limit_price : typing.Optional[float]
            The limit price associated with the order. For stop orders, this denotes the worst price for the stp or take_profit order. If no limitPrice is provided, the stp or take_profit order will trigger a market order. Leave undefined for trailing_stop orders.

        stop_price : typing.Optional[float]
            The stop price associated with a stop or take profit order. Required if orderType is stp or take_profit; leave undefined for trailing_stop orders.

        cli_ord_id : typing.Optional[str]
            The unique order identifier specified by the user.

        trigger_signal : typing.Optional[SendOrderRequestTriggerSignal]
            The signal used for triggering stp, take_profit, or trailing_stop orders.

        reduce_only : typing.Optional[bool]
            Set as true if the order should only reduce an existing position; any order increasing a position will be rejected.

        trailing_stop_max_deviation : typing.Optional[float]
            Maximum value of 50%, minimum value of 0.1% for 'PERCENT' maxDeviationUnit. Required if order type is trailing_stop.

        trailing_stop_deviation_unit : typing.Optional[SendOrderRequestTrailingStopDeviationUnit]
            Defines how the trailing trigger price is calculated from the requested trigger signal. Required if order type is trailing_stop.

        limit_price_offset_value : typing.Optional[float]
            Can only be set for triggers (e.g., order types take_profit, stop, and trailing_stop). Defines a relative limit price based on the trigger stopPrice. The offset can be positive or negative, with potential restrictions on value depending on limitPriceOffsetUnit.

        limit_price_offset_unit : typing.Optional[SendOrderRequestLimitPriceOffsetUnit]
            Defines the unit for the relative limit price distance from the trigger's stopPrice. Must be set together with limitPriceOffsetValue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.send_order_order_management()
        """
        _response = self._raw_client.send_order_order_management(
            process_before=process_before,
            order_type=order_type,
            symbol=symbol,
            side=side,
            size=size,
            limit_price=limit_price,
            stop_price=stop_price,
            cli_ord_id=cli_ord_id,
            trigger_signal=trigger_signal,
            reduce_only=reduce_only,
            trailing_stop_max_deviation=trailing_stop_max_deviation,
            trailing_stop_deviation_unit=trailing_stop_deviation_unit,
            limit_price_offset_value=limit_price_offset_value,
            limit_price_offset_unit=limit_price_offset_unit,
            request_options=request_options,
        )
        return _response.data

    def get_specific_orders_status_order_management(
        self,
        *,
        order_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cli_ord_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderResponse:
        """
        Returns information on specified orders which are open or were filled/cancelled in the last 5 seconds.

        Parameters
        ----------
        order_ids : typing.Optional[typing.Sequence[str]]
            UIDs associated with orders or triggers.

        cli_ord_ids : typing.Optional[typing.Sequence[str]]
            Client Order IDs associated with orders or triggers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_specific_orders_status_order_management()
        """
        _response = self._raw_client.get_specific_orders_status_order_management(
            order_ids=order_ids, cli_ord_ids=cli_ord_ids, request_options=request_options
        )
        return _response.data

    def get_initial_margin_requirements_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginRequestOrderType,
        symbol: str,
        side: GetDerivativesApiV3InitialmarginRequestSide,
        size: float,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderMarginResponse:
        """
        Get initial margin requirements.

        Parameters
        ----------
        order_type : GetDerivativesApiV3InitialmarginRequestOrderType
            The order type.

        symbol : str
            The symbol of the Futures.

        side : GetDerivativesApiV3InitialmarginRequestSide
            The direction of the order.

        size : float
            The size associated with the order.

        limit_price : typing.Optional[float]
            The limit price associated with the order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderMarginResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.trading import (
            GetDerivativesApiV3InitialmarginRequestOrderType,
            GetDerivativesApiV3InitialmarginRequestSide,
        )

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_initial_margin_requirements_order_management(
            order_type=GetDerivativesApiV3InitialmarginRequestOrderType.LMT,
            symbol="BTCUSD",
            side=GetDerivativesApiV3InitialmarginRequestSide.BUY,
            size=1.0,
            limit_price=50000.0,
        )
        """
        _response = self._raw_client.get_initial_margin_requirements_order_management(
            order_type=order_type,
            symbol=symbol,
            side=side,
            size=size,
            limit_price=limit_price,
            request_options=request_options,
        )
        return _response.data

    def get_maximum_order_size_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        symbol: str,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MaxOrderResponse:
        """
        This endpoint is only supported for multi-collateral futures.

        Parameters
        ----------
        order_type : GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType
            The order type.

        symbol : str
            The symbol of the Futures.

        limit_price : typing.Optional[float]
            The limit price associated with the order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaxOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.trading import (
            GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        )

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_maximum_order_size_order_management(
            order_type=GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType.LMT,
            symbol="BTCUSD",
            limit_price=50000.0,
        )
        """
        _response = self._raw_client.get_maximum_order_size_order_management(
            order_type=order_type, symbol=symbol, limit_price=limit_price, request_options=request_options
        )
        return _response.data

    def subaccount_status_subaccounts(
        self, subaccount_uid: str, *, trading_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Enable or disable trading on a subaccount

        Parameters
        ----------
        subaccount_uid : str

        trading_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.subaccount_status_subaccounts(
            subaccount_uid="subaccountUid",
            trading_enabled=True,
        )
        """
        _response = self._raw_client.subaccount_status_subaccounts(
            subaccount_uid, trading_enabled=trading_enabled, request_options=request_options
        )
        return _response.data

    def get_subaccounts_subaccounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SubaccountsResponse:
        """
        Return information about subaccounts, including balances and UIDs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubaccountsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_subaccounts_subaccounts()
        """
        _response = self._raw_client.get_subaccounts_subaccounts(request_options=request_options)
        return _response.data

    def initiate_wallet_transfer_transfers(
        self,
        *,
        from_account: str,
        to_account: str,
        unit: str,
        amount: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to transfer funds between two margin accounts with the same collateral currency, or between a margin account and your cash account.

        Parameters
        ----------
        from_account : str
            The wallet (cash or margin account) from which funds should be debited

        to_account : str
            The wallet (cash or margin account) to which funds should be credited

        unit : str
            The currency unit to transfer

        amount : str
            The amount to transfer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.initiate_wallet_transfer_transfers(
            from_account="fromAccount",
            to_account="toAccount",
            unit="unit",
            amount="amount",
        )
        """
        _response = self._raw_client.initiate_wallet_transfer_transfers(
            from_account=from_account, to_account=to_account, unit=unit, amount=amount, request_options=request_options
        )
        return _response.data

    def transfer_subaacount_transfers(
        self,
        *,
        from_user: str,
        to_user: str,
        from_account: str,
        to_account: str,
        unit: str,
        amount: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to transfer funds between the current account and a sub account, between two margin accounts with the same collateral currency, or between a margin account and your cash account.

        Parameters
        ----------
        from_user : str
            The user account (this or a sub account) from which funds should be debited

        to_user : str
            The user account (this or a sub account) to which funds should be credited

        from_account : str
            The wallet (cash or margin account) from which funds should be debited

        to_account : str
            The wallet (cash or margin account) to which funds should be credited

        unit : str
            The currency unit to transfer

        amount : typing.Optional[str]
            The amount to transfer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.transfer_subaacount_transfers(
            from_user="fromUser",
            to_user="toUser",
            from_account="fromAccount",
            to_account="toAccount",
            unit="unit",
        )
        """
        _response = self._raw_client.transfer_subaacount_transfers(
            from_user=from_user,
            to_user=to_user,
            from_account=from_account,
            to_account=to_account,
            unit=unit,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    def initiate_withdrawal_to_spot_wallet_transfers(
        self,
        *,
        currency: str,
        amount: str,
        source_wallet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to request to withdraw digital assets to your Kraken Spot wallet.<br>Wallet names can be found in the 'accounts' structure in the Get Wallets /accounts response.

        Parameters
        ----------
        currency : str
            The digital asset that shall be withdrawn back to spot wallet.

        amount : str
            The amount of currency that shall be withdrawn back to spot wallet.

        source_wallet : typing.Optional[str]
            The wallet from which the funds shall be withdrawn back to spot wallet. Default is "cash" wallet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.initiate_withdrawal_to_spot_wallet_transfers(
            currency="currency",
            amount="amount",
        )
        """
        _response = self._raw_client.initiate_withdrawal_to_spot_wallet_transfers(
            currency=currency, amount=amount, source_wallet=source_wallet, request_options=request_options
        )
        return _response.data

    def this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3AssignmentprogramCurrentResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3AssignmentprogramCurrentResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program()
        """
        _response = self._raw_client.this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
            request_options=request_options
        )
        return _response.data

    def this_endpoint_adds_an_assignment_program_preference_assignment_program(
        self,
        *,
        contract_type: typing.Optional[str] = OMIT,
        contract: typing.Optional[str] = OMIT,
        max_size: typing.Optional[float] = OMIT,
        max_position: typing.Optional[float] = OMIT,
        accept_long: typing.Optional[bool] = OMIT,
        accept_short: typing.Optional[bool] = OMIT,
        time_frame: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostDerivativesApiV3AssignmentprogramAddResponse:
        """
        Parameters
        ----------
        contract_type : typing.Optional[str]
            Type of contract for the assignment program preference. Options can be found in the 'accounts' structure in the Get Wallets /accounts response.

        contract : typing.Optional[str]
            A specific contract for this assignment program preference. Required for "flex" contracts if base/quote currencies are not included.

        max_size : typing.Optional[float]
            The maximum size for an assignment.

        max_position : typing.Optional[float]
            The maximum position.

        accept_long : typing.Optional[bool]
            Indicates if long positions are accepted. This field is required.

        accept_short : typing.Optional[bool]
            Indicates if short positions are accepted. This field is required.

        time_frame : typing.Optional[str]
            When the program preference is valid. This field is required.

        enabled : typing.Optional[bool]
            Indicates if the assignment is enabled. This field is required.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostDerivativesApiV3AssignmentprogramAddResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.this_endpoint_adds_an_assignment_program_preference_assignment_program()
        """
        _response = self._raw_client.this_endpoint_adds_an_assignment_program_preference_assignment_program(
            contract_type=contract_type,
            contract=contract,
            max_size=max_size,
            max_position=max_position,
            accept_long=accept_long,
            accept_short=accept_short,
            time_frame=time_frame,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    def deletes_an_assignment_program_preference_assignment_program(
        self, *, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostDerivativesApiV3AssignmentprogramDeleteResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostDerivativesApiV3AssignmentprogramDeleteResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.deletes_an_assignment_program_preference_assignment_program()
        """
        _response = self._raw_client.deletes_an_assignment_program_preference_assignment_program(
            id=id, request_options=request_options
        )
        return _response.data

    def lists_all_changes_in_assignment_program_preferences_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3AssignmentprogramHistoryResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3AssignmentprogramHistoryResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.lists_all_changes_in_assignment_program_preferences_assignment_program()
        """
        _response = self._raw_client.lists_all_changes_in_assignment_program_preferences_assignment_program(
            request_options=request_options
        )
        return _response.data

    def pnlpreferences_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3PnlpreferencesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3PnlpreferencesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.pnlpreferences_multi_collateral()
        """
        _response = self._raw_client.pnlpreferences_multi_collateral(request_options=request_options)
        return _response.data

    def set_pnl_currency_multi_collateral(
        self,
        *,
        symbol: typing.Optional[str] = OMIT,
        preference: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        The PNL currency preference is used to determine which currency to pay out when realizing PNL gains. Calling this API can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>89: Currency does not exist<br>90: Currency is not enabled for multi-collateral futures<br>41: Would cause liquidation

        Parameters
        ----------
        symbol : typing.Optional[str]

        preference : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.set_pnl_currency_multi_collateral()
        """
        _response = self._raw_client.set_pnl_currency_multi_collateral(
            symbol=symbol, preference=preference, request_options=request_options
        )
        return _response.data

    def get_the_leverage_setting_for_a_market_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3LeveragepreferencesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3LeveragepreferencesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_the_leverage_setting_for_a_market_multi_collateral()
        """
        _response = self._raw_client.get_the_leverage_setting_for_a_market_multi_collateral(
            request_options=request_options
        )
        return _response.data

    def set_the_leverage_setting_for_a_market_multi_collateral(
        self, *, symbol: str, max_leverage: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralResponse:
        """
        Sets a contract's margin mode, either 'isolated' or 'cross' margin.<br>When specifying a max leverage, the contract's margin mode will be isolated.<br>Calling this endpoint can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>41: Would cause liquidation

        Parameters
        ----------
        symbol : str

        max_leverage : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.set_the_leverage_setting_for_a_market_multi_collateral(
            symbol="symbol",
            max_leverage=1,
        )
        """
        _response = self._raw_client.set_the_leverage_setting_for_a_market_multi_collateral(
            symbol=symbol, max_leverage=max_leverage, request_options=request_options
        )
        return _response.data

    def platefroms_notifications_general(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3NotificationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3NotificationsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.platefroms_notifications_general()
        """
        _response = self._raw_client.platefroms_notifications_general(request_options=request_options)
        return _response.data

    def get_your_fills_historical_data(
        self, *, last_fill_time: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3FillsResponse:
        """
        This endpoint returns information on your filled orders for all futures contracts.

        Parameters
        ----------
        last_fill_time : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3FillsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_your_fills_historical_data(
            last_fill_time="lastFillTime",
        )
        """
        _response = self._raw_client.get_your_fills_historical_data(
            last_fill_time=last_fill_time, request_options=request_options
        )
        return _response.data

    def historical_funding_rates(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3HistoricalfundingratesResponse:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3HistoricalfundingratesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.historical_funding_rates(
            symbol="symbol",
        )
        """
        _response = self._raw_client.historical_funding_rates(symbol=symbol, request_options=request_options)
        return _response.data

    def get_current_self_trade_strategy(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3SelfTradeStrategyResponse:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3SelfTradeStrategyResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.get_current_self_trade_strategy(
            symbol="symbol",
        )
        """
        _response = self._raw_client.get_current_self_trade_strategy(symbol=symbol, request_options=request_options)
        return _response.data

    def update_self_trade_strategy(
        self,
        *,
        startegy: PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutDerivativesApiV3SelfTradeStrategyResponse:
        """
        Parameters
        ----------
        startegy : PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutDerivativesApiV3SelfTradeStrategyResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        from fern.trading import PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        from fern import FernApi

        client = FernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )
        client.trading.update_self_trade_strategy(
            startegy=PutDerivativesApiV3SelfTradeStrategyRequestStartegy.REJECT_MAKER,
        )
        """
        _response = self._raw_client.update_self_trade_strategy(startegy=startegy, request_options=request_options)
        return _response.data


class AsyncTradingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTradingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTradingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTradingClient
        """
        return self._raw_client

    async def get_trade_history_market_data(
        self,
        *,
        symbol: typing.Optional[str] = None,
        last_time: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SuccessResponse:
        """
        This endpoint returns the most recent 100 trades prior to the specified lastTime value up to past 7 days or recent trading engine restart (whichever is sooner).<br>If no lastTime specified, it will return 100 most recent trades.

        Parameters
        ----------
        symbol : typing.Optional[str]

        last_time : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SuccessResponse
            Success

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_trade_history_market_data(
                symbol="The symbol of the Futures",
                last_time="Returns the last 100 trades from the specified lastTime value.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_trade_history_market_data(
            symbol=symbol, last_time=last_time, request_options=request_options
        )
        return _response.data

    async def get_orderbook_market_data(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> OrderbookResponse:
        """
        This endpoint returns the entire non-cumulative order book of currently listed Futures contracts.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderbookResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_orderbook_market_data(
                symbol="The symbol of the Futures",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_orderbook_market_data(symbol=symbol, request_options=request_options)
        return _response.data

    async def get_tickers_market_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TickersResponse:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TickersResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_tickers_market_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tickers_market_data(request_options=request_options)
        return _response.data

    async def get_tickers_by_symbol_market_data(
        self, symbol: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TickersItems:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TickersItems
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_tickers_by_symbol_market_data(
                symbol="symbol",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tickers_by_symbol_market_data(symbol, request_options=request_options)
        return _response.data

    async def get_instrument_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstrumentsResponse:
        """
        This endpoint returns specifications for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstrumentsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_instrument_instrument_details()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_instrument_instrument_details(request_options=request_options)
        return _response.data

    async def get_instrument_status_list_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InstrumentStatusResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InstrumentStatusResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_instrument_status_list_instrument_details()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_instrument_status_list_instrument_details(
            request_options=request_options
        )
        return _response.data

    async def get_instrument_status_instrument_details(
        self, tradeable: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TradeableResponse:
        """
        Parameters
        ----------
        tradeable : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TradeableResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_instrument_status_instrument_details(
                tradeable="tradeable",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_instrument_status_instrument_details(
            tradeable, request_options=request_options
        )
        return _response.data

    async def get_fee_schedules_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeeResponse:
        """
        This endpoint lists all fee schedules.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeeResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_fee_schedules_fee_schedules()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fee_schedules_fee_schedules(request_options=request_options)
        return _response.data

    async def get_fee_schedules_volumes_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> FeeVolumeResponse:
        """
        Returns your fee schedule volumes for each fee schedule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        FeeVolumeResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_fee_schedules_volumes_fee_schedules()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fee_schedules_volumes_fee_schedules(request_options=request_options)
        return _response.data

    async def get_wallets_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccountsResponse:
        """
        This endpoint returns key information relating to all your accounts which may either be cash accounts or margin accounts. This includes digital asset balances, instrument balances, margin requirements, margin trigger estimates and auxiliary information such as available funds, PnL of open positions and portfolio value.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccountsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_wallets_account_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_wallets_account_information(request_options=request_options)
        return _response.data

    async def get_open_positions_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenPositionsResponse:
        """
        This endpoint returns the size and average entry price of all open positions in Futures contracts. This includes Futures contracts that have matured but have not yet been settled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenPositionsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_open_positions_account_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_open_positions_account_information(request_options=request_options)
        return _response.data

    async def get_position_percentile_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PositionResponse:
        """
        This endpoint returns the percentile of the open position in case of unwinding.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PositionResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_position_percentile_account_information()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_position_percentile_account_information(request_options=request_options)
        return _response.data

    async def batch_order_management_order_management(
        self,
        *,
        process_before: typing.Optional[str] = OMIT,
        json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> BatchOrderResponse:
        """
        This endpoint allows sending limit or stop order(s) and/or cancelling open order(s) and/or editing open order(s) for a currently listed Futures contract in batch.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.

        Parameters
        ----------
        process_before : typing.Optional[str]
            The time before which the request should be processed, otherwise it is rejected.

        json : typing.Optional[str]
            This parameter is required to be encoded as a JSON string.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        BatchOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.batch_order_management_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_order_management_order_management(
            process_before=process_before, json=json, request_options=request_options
        )
        return _response.data

    async def batch_order_cancel_order_management(
        self, *, symbol: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CancelOrderResponse:
        """
        This endpoint allows cancelling orders which are associated with a future's contract or a margin account. If no arguments are specified all open orders will be cancelled.

        Parameters
        ----------
        symbol : typing.Optional[str]
            A futures product to cancel all open orders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.batch_order_cancel_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.batch_order_cancel_order_management(
            symbol=symbol, request_options=request_options
        )
        return _response.data

    async def dead_mans_switch_order_management(
        self, *, timeout: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> DeadManSwitchResponse:
        """
        This endpoint provides a Dead Man's Switch mechanism to protect the user from network malfunctions. The user can send a request with a timeout in seconds which will trigger a countdown timer that will cancel all user orders when timeout expires. The user has to keep sending request to push back the timeout expiration or they can deactivate the mechanism by specifying a timeout of zero (0).<br>The recommended mechanism usage is making a call every 15 to 20 seconds and provide a timeout of 60 seconds. This allows the user to keep the orders in place on a brief network failure, while keeping them safe in case of a network breakdown.

        Parameters
        ----------
        timeout : typing.Optional[str]
            The timeout specified in seconds.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeadManSwitchResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.dead_mans_switch_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.dead_mans_switch_order_management(
            timeout=timeout, request_options=request_options
        )
        return _response.data

    async def cancel_order_order_management(
        self,
        *,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        process_before: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CancelResponse:
        """
        This endpoint allows cancelling an open order for a Futures contract.

        Parameters
        ----------
        order_id : typing.Optional[str]
            The unique identifier of the order to be cancelled.

        cli_ord_id : typing.Optional[str]
            The client unique identifier of the order to be cancelled.

        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CancelResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.cancel_order_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_order_order_management(
            order_id=order_id, cli_ord_id=cli_ord_id, process_before=process_before, request_options=request_options
        )
        return _response.data

    async def edit_order_order_management(
        self,
        *,
        process_before: typing.Optional[dt.datetime] = OMIT,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        size: typing.Optional[float] = OMIT,
        limit_price: typing.Optional[float] = OMIT,
        stop_price: typing.Optional[float] = OMIT,
        trailing_stop_max_deviation: typing.Optional[float] = OMIT,
        trailing_stop_deviation_unit: typing.Optional[EditOrderTrailingStopDeviationUnit] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EditOrderResponse:
        """
        This endpoint allows editing an existing order for a currently listed Futures contract.<br>When editing an order, if the trailingStopMaxDeviation and trailingStopDeviationUnit parameters are sent unchanged, the system will recalculate a new stop price upon successful order modification.

        Parameters
        ----------
        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected.

        order_id : typing.Optional[str]
            ID of the order you wish to edit. Required if `cliOrdId` is not included.

        cli_ord_id : typing.Optional[str]
            The order identity specified by the user. It must be globally unique. Required if `orderId` is not included.

        size : typing.Optional[float]
            The size associated with the order.

        limit_price : typing.Optional[float]
            The limit price associated with the order. Must not exceed the tick size of the contract.

        stop_price : typing.Optional[float]
            The stop price associated with a stop order. Required if the old `orderType` is stp. Must not exceed the tick size of the contract. For stp orders, `limitPrice` is also required and denotes the worst price at which the stp order can get filled.

        trailing_stop_max_deviation : typing.Optional[float]
            Maximum value of 50%, minimum value of 0.1% for 'PERCENT' `maxDeviationUnit`. Relevant only for trailing stop orders.

        trailing_stop_deviation_unit : typing.Optional[EditOrderTrailingStopDeviationUnit]
            Defines how the trailing trigger price is calculated from the requested trigger signal. Relevant only for trailing stop orders.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EditOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.edit_order_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_order_order_management(
            process_before=process_before,
            order_id=order_id,
            cli_ord_id=cli_ord_id,
            size=size,
            limit_price=limit_price,
            stop_price=stop_price,
            trailing_stop_max_deviation=trailing_stop_max_deviation,
            trailing_stop_deviation_unit=trailing_stop_deviation_unit,
            request_options=request_options,
        )
        return _response.data

    async def open_order_order_management(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OpenOrderResponse:
        """
        This endpoint returns information on all open orders for all Futures contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OpenOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.open_order_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.open_order_order_management(request_options=request_options)
        return _response.data

    async def send_order_order_management(
        self,
        *,
        process_before: typing.Optional[dt.datetime] = OMIT,
        order_type: typing.Optional[SendOrderRequestOrderType] = OMIT,
        symbol: typing.Optional[str] = OMIT,
        side: typing.Optional[SendOrderRequestSide] = OMIT,
        size: typing.Optional[float] = OMIT,
        limit_price: typing.Optional[float] = OMIT,
        stop_price: typing.Optional[float] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        trigger_signal: typing.Optional[SendOrderRequestTriggerSignal] = OMIT,
        reduce_only: typing.Optional[bool] = OMIT,
        trailing_stop_max_deviation: typing.Optional[float] = OMIT,
        trailing_stop_deviation_unit: typing.Optional[SendOrderRequestTrailingStopDeviationUnit] = OMIT,
        limit_price_offset_value: typing.Optional[float] = OMIT,
        limit_price_offset_unit: typing.Optional[SendOrderRequestLimitPriceOffsetUnit] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SendOrderResponse:
        """
        This endpoint allows sending a limit, stop, take profit or immediate-or-cancel order for a currently listed Futures contract.

        Parameters
        ----------
        process_before : typing.Optional[dt.datetime]
            The time before which the request should be processed; otherwise, it is rejected.

        order_type : typing.Optional[SendOrderRequestOrderType]
            The type of order.

        symbol : typing.Optional[str]
            The symbol of the Futures.

        side : typing.Optional[SendOrderRequestSide]
            The direction of the order.

        size : typing.Optional[float]
            The size associated with the order. Note that different Futures have different contract sizes.

        limit_price : typing.Optional[float]
            The limit price associated with the order. For stop orders, this denotes the worst price for the stp or take_profit order. If no limitPrice is provided, the stp or take_profit order will trigger a market order. Leave undefined for trailing_stop orders.

        stop_price : typing.Optional[float]
            The stop price associated with a stop or take profit order. Required if orderType is stp or take_profit; leave undefined for trailing_stop orders.

        cli_ord_id : typing.Optional[str]
            The unique order identifier specified by the user.

        trigger_signal : typing.Optional[SendOrderRequestTriggerSignal]
            The signal used for triggering stp, take_profit, or trailing_stop orders.

        reduce_only : typing.Optional[bool]
            Set as true if the order should only reduce an existing position; any order increasing a position will be rejected.

        trailing_stop_max_deviation : typing.Optional[float]
            Maximum value of 50%, minimum value of 0.1% for 'PERCENT' maxDeviationUnit. Required if order type is trailing_stop.

        trailing_stop_deviation_unit : typing.Optional[SendOrderRequestTrailingStopDeviationUnit]
            Defines how the trailing trigger price is calculated from the requested trigger signal. Required if order type is trailing_stop.

        limit_price_offset_value : typing.Optional[float]
            Can only be set for triggers (e.g., order types take_profit, stop, and trailing_stop). Defines a relative limit price based on the trigger stopPrice. The offset can be positive or negative, with potential restrictions on value depending on limitPriceOffsetUnit.

        limit_price_offset_unit : typing.Optional[SendOrderRequestLimitPriceOffsetUnit]
            Defines the unit for the relative limit price distance from the trigger's stopPrice. Must be set together with limitPriceOffsetValue.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SendOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.send_order_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.send_order_order_management(
            process_before=process_before,
            order_type=order_type,
            symbol=symbol,
            side=side,
            size=size,
            limit_price=limit_price,
            stop_price=stop_price,
            cli_ord_id=cli_ord_id,
            trigger_signal=trigger_signal,
            reduce_only=reduce_only,
            trailing_stop_max_deviation=trailing_stop_max_deviation,
            trailing_stop_deviation_unit=trailing_stop_deviation_unit,
            limit_price_offset_value=limit_price_offset_value,
            limit_price_offset_unit=limit_price_offset_unit,
            request_options=request_options,
        )
        return _response.data

    async def get_specific_orders_status_order_management(
        self,
        *,
        order_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cli_ord_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderResponse:
        """
        Returns information on specified orders which are open or were filled/cancelled in the last 5 seconds.

        Parameters
        ----------
        order_ids : typing.Optional[typing.Sequence[str]]
            UIDs associated with orders or triggers.

        cli_ord_ids : typing.Optional[typing.Sequence[str]]
            Client Order IDs associated with orders or triggers.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_specific_orders_status_order_management()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_specific_orders_status_order_management(
            order_ids=order_ids, cli_ord_ids=cli_ord_ids, request_options=request_options
        )
        return _response.data

    async def get_initial_margin_requirements_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginRequestOrderType,
        symbol: str,
        side: GetDerivativesApiV3InitialmarginRequestSide,
        size: float,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> OrderMarginResponse:
        """
        Get initial margin requirements.

        Parameters
        ----------
        order_type : GetDerivativesApiV3InitialmarginRequestOrderType
            The order type.

        symbol : str
            The symbol of the Futures.

        side : GetDerivativesApiV3InitialmarginRequestSide
            The direction of the order.

        size : float
            The size associated with the order.

        limit_price : typing.Optional[float]
            The limit price associated with the order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OrderMarginResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.trading import (
            GetDerivativesApiV3InitialmarginRequestOrderType,
            GetDerivativesApiV3InitialmarginRequestSide,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_initial_margin_requirements_order_management(
                order_type=GetDerivativesApiV3InitialmarginRequestOrderType.LMT,
                symbol="BTCUSD",
                side=GetDerivativesApiV3InitialmarginRequestSide.BUY,
                size=1.0,
                limit_price=50000.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_initial_margin_requirements_order_management(
            order_type=order_type,
            symbol=symbol,
            side=side,
            size=size,
            limit_price=limit_price,
            request_options=request_options,
        )
        return _response.data

    async def get_maximum_order_size_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        symbol: str,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MaxOrderResponse:
        """
        This endpoint is only supported for multi-collateral futures.

        Parameters
        ----------
        order_type : GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType
            The order type.

        symbol : str
            The symbol of the Futures.

        limit_price : typing.Optional[float]
            The limit price associated with the order.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MaxOrderResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.trading import (
            GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_maximum_order_size_order_management(
                order_type=GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType.LMT,
                symbol="BTCUSD",
                limit_price=50000.0,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_maximum_order_size_order_management(
            order_type=order_type, symbol=symbol, limit_price=limit_price, request_options=request_options
        )
        return _response.data

    async def subaccount_status_subaccounts(
        self, subaccount_uid: str, *, trading_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> bool:
        """
        Enable or disable trading on a subaccount

        Parameters
        ----------
        subaccount_uid : str

        trading_enabled : bool

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        bool
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.subaccount_status_subaccounts(
                subaccount_uid="subaccountUid",
                trading_enabled=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.subaccount_status_subaccounts(
            subaccount_uid, trading_enabled=trading_enabled, request_options=request_options
        )
        return _response.data

    async def get_subaccounts_subaccounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SubaccountsResponse:
        """
        Return information about subaccounts, including balances and UIDs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SubaccountsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_subaccounts_subaccounts()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_subaccounts_subaccounts(request_options=request_options)
        return _response.data

    async def initiate_wallet_transfer_transfers(
        self,
        *,
        from_account: str,
        to_account: str,
        unit: str,
        amount: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to transfer funds between two margin accounts with the same collateral currency, or between a margin account and your cash account.

        Parameters
        ----------
        from_account : str
            The wallet (cash or margin account) from which funds should be debited

        to_account : str
            The wallet (cash or margin account) to which funds should be credited

        unit : str
            The currency unit to transfer

        amount : str
            The amount to transfer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.initiate_wallet_transfer_transfers(
                from_account="fromAccount",
                to_account="toAccount",
                unit="unit",
                amount="amount",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.initiate_wallet_transfer_transfers(
            from_account=from_account, to_account=to_account, unit=unit, amount=amount, request_options=request_options
        )
        return _response.data

    async def transfer_subaacount_transfers(
        self,
        *,
        from_user: str,
        to_user: str,
        from_account: str,
        to_account: str,
        unit: str,
        amount: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to transfer funds between the current account and a sub account, between two margin accounts with the same collateral currency, or between a margin account and your cash account.

        Parameters
        ----------
        from_user : str
            The user account (this or a sub account) from which funds should be debited

        to_user : str
            The user account (this or a sub account) to which funds should be credited

        from_account : str
            The wallet (cash or margin account) from which funds should be debited

        to_account : str
            The wallet (cash or margin account) to which funds should be credited

        unit : str
            The currency unit to transfer

        amount : typing.Optional[str]
            The amount to transfer

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.transfer_subaacount_transfers(
                from_user="fromUser",
                to_user="toUser",
                from_account="fromAccount",
                to_account="toAccount",
                unit="unit",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.transfer_subaacount_transfers(
            from_user=from_user,
            to_user=to_user,
            from_account=from_account,
            to_account=to_account,
            unit=unit,
            amount=amount,
            request_options=request_options,
        )
        return _response.data

    async def initiate_withdrawal_to_spot_wallet_transfers(
        self,
        *,
        currency: str,
        amount: str,
        source_wallet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        This endpoint allows you to request to withdraw digital assets to your Kraken Spot wallet.<br>Wallet names can be found in the 'accounts' structure in the Get Wallets /accounts response.

        Parameters
        ----------
        currency : str
            The digital asset that shall be withdrawn back to spot wallet.

        amount : str
            The amount of currency that shall be withdrawn back to spot wallet.

        source_wallet : typing.Optional[str]
            The wallet from which the funds shall be withdrawn back to spot wallet. Default is "cash" wallet.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.initiate_withdrawal_to_spot_wallet_transfers(
                currency="currency",
                amount="amount",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.initiate_withdrawal_to_spot_wallet_transfers(
            currency=currency, amount=amount, source_wallet=source_wallet, request_options=request_options
        )
        return _response.data

    async def this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3AssignmentprogramCurrentResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3AssignmentprogramCurrentResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program()


        asyncio.run(main())
        """
        _response = await self._raw_client.this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
            request_options=request_options
        )
        return _response.data

    async def this_endpoint_adds_an_assignment_program_preference_assignment_program(
        self,
        *,
        contract_type: typing.Optional[str] = OMIT,
        contract: typing.Optional[str] = OMIT,
        max_size: typing.Optional[float] = OMIT,
        max_position: typing.Optional[float] = OMIT,
        accept_long: typing.Optional[bool] = OMIT,
        accept_short: typing.Optional[bool] = OMIT,
        time_frame: typing.Optional[str] = OMIT,
        enabled: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostDerivativesApiV3AssignmentprogramAddResponse:
        """
        Parameters
        ----------
        contract_type : typing.Optional[str]
            Type of contract for the assignment program preference. Options can be found in the 'accounts' structure in the Get Wallets /accounts response.

        contract : typing.Optional[str]
            A specific contract for this assignment program preference. Required for "flex" contracts if base/quote currencies are not included.

        max_size : typing.Optional[float]
            The maximum size for an assignment.

        max_position : typing.Optional[float]
            The maximum position.

        accept_long : typing.Optional[bool]
            Indicates if long positions are accepted. This field is required.

        accept_short : typing.Optional[bool]
            Indicates if short positions are accepted. This field is required.

        time_frame : typing.Optional[str]
            When the program preference is valid. This field is required.

        enabled : typing.Optional[bool]
            Indicates if the assignment is enabled. This field is required.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostDerivativesApiV3AssignmentprogramAddResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.this_endpoint_adds_an_assignment_program_preference_assignment_program()


        asyncio.run(main())
        """
        _response = await self._raw_client.this_endpoint_adds_an_assignment_program_preference_assignment_program(
            contract_type=contract_type,
            contract=contract,
            max_size=max_size,
            max_position=max_position,
            accept_long=accept_long,
            accept_short=accept_short,
            time_frame=time_frame,
            enabled=enabled,
            request_options=request_options,
        )
        return _response.data

    async def deletes_an_assignment_program_preference_assignment_program(
        self, *, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> PostDerivativesApiV3AssignmentprogramDeleteResponse:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostDerivativesApiV3AssignmentprogramDeleteResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.deletes_an_assignment_program_preference_assignment_program()


        asyncio.run(main())
        """
        _response = await self._raw_client.deletes_an_assignment_program_preference_assignment_program(
            id=id, request_options=request_options
        )
        return _response.data

    async def lists_all_changes_in_assignment_program_preferences_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3AssignmentprogramHistoryResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3AssignmentprogramHistoryResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.lists_all_changes_in_assignment_program_preferences_assignment_program()


        asyncio.run(main())
        """
        _response = await self._raw_client.lists_all_changes_in_assignment_program_preferences_assignment_program(
            request_options=request_options
        )
        return _response.data

    async def pnlpreferences_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3PnlpreferencesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3PnlpreferencesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.pnlpreferences_multi_collateral()


        asyncio.run(main())
        """
        _response = await self._raw_client.pnlpreferences_multi_collateral(request_options=request_options)
        return _response.data

    async def set_pnl_currency_multi_collateral(
        self,
        *,
        symbol: typing.Optional[str] = OMIT,
        preference: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GeneralResponse:
        """
        The PNL currency preference is used to determine which currency to pay out when realizing PNL gains. Calling this API can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>89: Currency does not exist<br>90: Currency is not enabled for multi-collateral futures<br>41: Would cause liquidation

        Parameters
        ----------
        symbol : typing.Optional[str]

        preference : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.set_pnl_currency_multi_collateral()


        asyncio.run(main())
        """
        _response = await self._raw_client.set_pnl_currency_multi_collateral(
            symbol=symbol, preference=preference, request_options=request_options
        )
        return _response.data

    async def get_the_leverage_setting_for_a_market_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3LeveragepreferencesResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3LeveragepreferencesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_the_leverage_setting_for_a_market_multi_collateral()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_the_leverage_setting_for_a_market_multi_collateral(
            request_options=request_options
        )
        return _response.data

    async def set_the_leverage_setting_for_a_market_multi_collateral(
        self, *, symbol: str, max_leverage: int, request_options: typing.Optional[RequestOptions] = None
    ) -> GeneralResponse:
        """
        Sets a contract's margin mode, either 'isolated' or 'cross' margin.<br>When specifying a max leverage, the contract's margin mode will be isolated.<br>Calling this endpoint can result in the following error codes:<br>87: Contract does not exist<br>88: Contract not a multi-collateral futures contract<br>41: Would cause liquidation

        Parameters
        ----------
        symbol : str

        max_leverage : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GeneralResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.set_the_leverage_setting_for_a_market_multi_collateral(
                symbol="symbol",
                max_leverage=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_the_leverage_setting_for_a_market_multi_collateral(
            symbol=symbol, max_leverage=max_leverage, request_options=request_options
        )
        return _response.data

    async def platefroms_notifications_general(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3NotificationsResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3NotificationsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.platefroms_notifications_general()


        asyncio.run(main())
        """
        _response = await self._raw_client.platefroms_notifications_general(request_options=request_options)
        return _response.data

    async def get_your_fills_historical_data(
        self, *, last_fill_time: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3FillsResponse:
        """
        This endpoint returns information on your filled orders for all futures contracts.

        Parameters
        ----------
        last_fill_time : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3FillsResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_your_fills_historical_data(
                last_fill_time="lastFillTime",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_your_fills_historical_data(
            last_fill_time=last_fill_time, request_options=request_options
        )
        return _response.data

    async def historical_funding_rates(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3HistoricalfundingratesResponse:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3HistoricalfundingratesResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.historical_funding_rates(
                symbol="symbol",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.historical_funding_rates(symbol=symbol, request_options=request_options)
        return _response.data

    async def get_current_self_trade_strategy(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDerivativesApiV3SelfTradeStrategyResponse:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDerivativesApiV3SelfTradeStrategyResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.get_current_self_trade_strategy(
                symbol="symbol",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_self_trade_strategy(
            symbol=symbol, request_options=request_options
        )
        return _response.data

    async def update_self_trade_strategy(
        self,
        *,
        startegy: PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutDerivativesApiV3SelfTradeStrategyResponse:
        """
        Parameters
        ----------
        startegy : PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutDerivativesApiV3SelfTradeStrategyResponse
            SUCCESSFUL REQUEST

        Examples
        --------
        import asyncio

        from fern.trading import PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        from fern import AsyncFernApi

        client = AsyncFernApi(
            authent="YOUR_AUTHENT",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.trading.update_self_trade_strategy(
                startegy=PutDerivativesApiV3SelfTradeStrategyRequestStartegy.REJECT_MAKER,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_self_trade_strategy(
            startegy=startegy, request_options=request_options
        )
        return _response.data
