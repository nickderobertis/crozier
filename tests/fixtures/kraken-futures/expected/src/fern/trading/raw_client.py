

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.not_found_error import NotFoundError
from ..types.accounts_response import AccountsResponse
from ..types.batch_order_response import BatchOrderResponse
from ..types.cancel_order_response import CancelOrderResponse
from ..types.cancel_response import CancelResponse
from ..types.dead_man_switch_response import DeadManSwitchResponse
from ..types.edit_order_response import EditOrderResponse
from ..types.error_response import ErrorResponse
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTradingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_trade_history_market_data(
        self,
        *,
        symbol: typing.Optional[str] = None,
        last_time: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[SuccessResponse]:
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
        HttpResponse[SuccessResponse]
            Success
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/history",
            method="GET",
            params={
                "symbol": symbol,
                "lastTime": last_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SuccessResponse,
                    parse_obj_as(
                        type_=SuccessResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_orderbook_market_data(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OrderbookResponse]:
        """
        This endpoint returns the entire non-cumulative order book of currently listed Futures contracts.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OrderbookResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/orderbook",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderbookResponse,
                    parse_obj_as(
                        type_=OrderbookResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_tickers_market_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TickersResponse]:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TickersResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/tickers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TickersResponse,
                    parse_obj_as(
                        type_=TickersResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_tickers_by_symbol_market_data(
        self, symbol: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TickersItems]:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TickersItems]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/tickers/{encode_path_param(symbol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TickersItems,
                    parse_obj_as(
                        type_=TickersItems,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_instrument_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InstrumentsResponse]:
        """
        This endpoint returns specifications for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InstrumentsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/instruments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InstrumentsResponse,
                    parse_obj_as(
                        type_=InstrumentsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_instrument_status_list_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[InstrumentStatusResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[InstrumentStatusResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/instruments/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InstrumentStatusResponse,
                    parse_obj_as(
                        type_=InstrumentStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_instrument_status_instrument_details(
        self, tradeable: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[TradeableResponse]:
        """
        Parameters
        ----------
        tradeable : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[TradeableResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/instruments/{encode_path_param(tradeable)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TradeableResponse,
                    parse_obj_as(
                        type_=TradeableResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_fee_schedules_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FeeResponse]:
        """
        This endpoint lists all fee schedules.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeeResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/feeschedules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeeResponse,
                    parse_obj_as(
                        type_=FeeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_fee_schedules_volumes_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[FeeVolumeResponse]:
        """
        Returns your fee schedule volumes for each fee schedule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FeeVolumeResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/feeschedules/volumes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeeVolumeResponse,
                    parse_obj_as(
                        type_=FeeVolumeResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_wallets_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AccountsResponse]:
        """
        This endpoint returns key information relating to all your accounts which may either be cash accounts or margin accounts. This includes digital asset balances, instrument balances, margin requirements, margin trigger estimates and auxiliary information such as available funds, PnL of open positions and portfolio value.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AccountsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AccountsResponse,
                    parse_obj_as(
                        type_=AccountsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_open_positions_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OpenPositionsResponse]:
        """
        This endpoint returns the size and average entry price of all open positions in Futures contracts. This includes Futures contracts that have matured but have not yet been settled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OpenPositionsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/openpositions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenPositionsResponse,
                    parse_obj_as(
                        type_=OpenPositionsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_position_percentile_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PositionResponse]:
        """
        This endpoint returns the percentile of the open position in case of unwinding.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PositionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/unwindqueue",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PositionResponse,
                    parse_obj_as(
                        type_=PositionResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def batch_order_management_order_management(
        self,
        *,
        process_before: typing.Optional[str] = OMIT,
        json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[BatchOrderResponse]:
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
        HttpResponse[BatchOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/batchorder",
            method="POST",
            json={
                "processBefore": process_before,
                "json": json,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchOrderResponse,
                    parse_obj_as(
                        type_=BatchOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def batch_order_cancel_order_management(
        self, *, symbol: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CancelOrderResponse]:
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
        HttpResponse[CancelOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelallorders",
            method="POST",
            json={
                "symbol": symbol,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelOrderResponse,
                    parse_obj_as(
                        type_=CancelOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def dead_mans_switch_order_management(
        self, *, timeout: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[DeadManSwitchResponse]:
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
        HttpResponse[DeadManSwitchResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelallordersafter",
            method="POST",
            json={
                "timeout": timeout,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeadManSwitchResponse,
                    parse_obj_as(
                        type_=DeadManSwitchResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def cancel_order_order_management(
        self,
        *,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        process_before: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CancelResponse]:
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
        HttpResponse[CancelResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelorder",
            method="POST",
            json={
                "order_id": order_id,
                "cliOrdId": cli_ord_id,
                "processBefore": process_before,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelResponse,
                    parse_obj_as(
                        type_=CancelResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[EditOrderResponse]:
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
        HttpResponse[EditOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/editorder",
            method="POST",
            json={
                "processBefore": process_before,
                "orderId": order_id,
                "cliOrdId": cli_ord_id,
                "size": size,
                "limitPrice": limit_price,
                "stopPrice": stop_price,
                "trailingStopMaxDeviation": trailing_stop_max_deviation,
                "trailingStopDeviationUnit": trailing_stop_deviation_unit,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EditOrderResponse,
                    parse_obj_as(
                        type_=EditOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def open_order_order_management(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OpenOrderResponse]:
        """
        This endpoint returns information on all open orders for all Futures contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OpenOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/openorders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenOrderResponse,
                    parse_obj_as(
                        type_=OpenOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[SendOrderResponse]:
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
        HttpResponse[SendOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/sendorder",
            method="POST",
            json={
                "processBefore": process_before,
                "orderType": order_type,
                "symbol": symbol,
                "side": side,
                "size": size,
                "limitPrice": limit_price,
                "stopPrice": stop_price,
                "cliOrdId": cli_ord_id,
                "triggerSignal": trigger_signal,
                "reduceOnly": reduce_only,
                "trailingStopMaxDeviation": trailing_stop_max_deviation,
                "trailingStopDeviationUnit": trailing_stop_deviation_unit,
                "limitPriceOffsetValue": limit_price_offset_value,
                "limitPriceOffsetUnit": limit_price_offset_unit,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SendOrderResponse,
                    parse_obj_as(
                        type_=SendOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_specific_orders_status_order_management(
        self,
        *,
        order_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cli_ord_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrderResponse]:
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
        HttpResponse[OrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/orders/status",
            method="POST",
            json={
                "orderIds": order_ids,
                "cliOrdIds": cli_ord_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderResponse,
                    parse_obj_as(
                        type_=OrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_initial_margin_requirements_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginRequestOrderType,
        symbol: str,
        side: GetDerivativesApiV3InitialmarginRequestSide,
        size: float,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[OrderMarginResponse]:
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
        HttpResponse[OrderMarginResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/initialmargin",
            method="GET",
            params={
                "orderType": order_type,
                "symbol": symbol,
                "side": side,
                "size": size,
                "limitPrice": limit_price,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderMarginResponse,
                    parse_obj_as(
                        type_=OrderMarginResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_maximum_order_size_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        symbol: str,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[MaxOrderResponse]:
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
        HttpResponse[MaxOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/initialmargin/maxordersize",
            method="GET",
            params={
                "orderType": order_type,
                "symbol": symbol,
                "limitPrice": limit_price,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MaxOrderResponse,
                    parse_obj_as(
                        type_=MaxOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def subaccount_status_subaccounts(
        self, subaccount_uid: str, *, trading_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[bool]:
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
        HttpResponse[bool]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/subaccount/{encode_path_param(subaccount_uid)}/trading-enabled",
            method="PUT",
            params={
                "tradingEnabled": trading_enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_subaccounts_subaccounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[SubaccountsResponse]:
        """
        Return information about subaccounts, including balances and UIDs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[SubaccountsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/subaccounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubaccountsResponse,
                    parse_obj_as(
                        type_=SubaccountsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def initiate_wallet_transfer_transfers(
        self,
        *,
        from_account: str,
        to_account: str,
        unit: str,
        amount: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneralResponse]:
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
        HttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/transfer",
            method="POST",
            json={
                "fromAccount": from_account,
                "toAccount": to_account,
                "unit": unit,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[GeneralResponse]:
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
        HttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/transfer/subaccount",
            method="POST",
            json={
                "fromUser": from_user,
                "toUser": to_user,
                "fromAccount": from_account,
                "toAccount": to_account,
                "unit": unit,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def initiate_withdrawal_to_spot_wallet_transfers(
        self,
        *,
        currency: str,
        amount: str,
        source_wallet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneralResponse]:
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
        HttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/withdrawal",
            method="POST",
            json={
                "currency": currency,
                "amount": amount,
                "sourceWallet": source_wallet,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3AssignmentprogramCurrentResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3AssignmentprogramCurrentResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/current",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3AssignmentprogramCurrentResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3AssignmentprogramCurrentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[PostDerivativesApiV3AssignmentprogramAddResponse]:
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
        HttpResponse[PostDerivativesApiV3AssignmentprogramAddResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/add",
            method="POST",
            json={
                "contractType": contract_type,
                "contract": contract,
                "maxSize": max_size,
                "maxPosition": max_position,
                "acceptLong": accept_long,
                "acceptShort": accept_short,
                "timeFrame": time_frame,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostDerivativesApiV3AssignmentprogramAddResponse,
                    parse_obj_as(
                        type_=PostDerivativesApiV3AssignmentprogramAddResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def deletes_an_assignment_program_preference_assignment_program(
        self, *, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[PostDerivativesApiV3AssignmentprogramDeleteResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PostDerivativesApiV3AssignmentprogramDeleteResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/delete",
            method="POST",
            json={
                "id": id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostDerivativesApiV3AssignmentprogramDeleteResponse,
                    parse_obj_as(
                        type_=PostDerivativesApiV3AssignmentprogramDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def lists_all_changes_in_assignment_program_preferences_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3AssignmentprogramHistoryResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3AssignmentprogramHistoryResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3AssignmentprogramHistoryResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3AssignmentprogramHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def pnlpreferences_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3PnlpreferencesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3PnlpreferencesResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/pnlpreferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3PnlpreferencesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3PnlpreferencesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_pnl_currency_multi_collateral(
        self,
        *,
        symbol: typing.Optional[str] = OMIT,
        preference: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GeneralResponse]:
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
        HttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/pnlpreferences",
            method="PUT",
            json={
                "symbol": symbol,
                "preference": preference,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_the_leverage_setting_for_a_market_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3LeveragepreferencesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3LeveragepreferencesResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/leveragepreferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3LeveragepreferencesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3LeveragepreferencesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_the_leverage_setting_for_a_market_multi_collateral(
        self, *, symbol: str, max_leverage: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GeneralResponse]:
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
        HttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/leveragepreferences",
            method="PUT",
            params={
                "symbol": symbol,
                "maxLeverage": max_leverage,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def platefroms_notifications_general(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3NotificationsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3NotificationsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3NotificationsResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3NotificationsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_your_fills_historical_data(
        self, *, last_fill_time: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3FillsResponse]:
        """
        This endpoint returns information on your filled orders for all futures contracts.

        Parameters
        ----------
        last_fill_time : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3FillsResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/fills",
            method="GET",
            params={
                "lastFillTime": last_fill_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3FillsResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3FillsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def historical_funding_rates(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3HistoricalfundingratesResponse]:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3HistoricalfundingratesResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/historicalfundingrates",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3HistoricalfundingratesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3HistoricalfundingratesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_current_self_trade_strategy(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[GetDerivativesApiV3SelfTradeStrategyResponse]:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetDerivativesApiV3SelfTradeStrategyResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/self-trade-strategy",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3SelfTradeStrategyResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3SelfTradeStrategyResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_self_trade_strategy(
        self,
        *,
        startegy: PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PutDerivativesApiV3SelfTradeStrategyResponse]:
        """
        Parameters
        ----------
        startegy : PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PutDerivativesApiV3SelfTradeStrategyResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/self-trade-strategy",
            method="PUT",
            params={
                "startegy": startegy,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PutDerivativesApiV3SelfTradeStrategyResponse,
                    parse_obj_as(
                        type_=PutDerivativesApiV3SelfTradeStrategyResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawTradingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_trade_history_market_data(
        self,
        *,
        symbol: typing.Optional[str] = None,
        last_time: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[SuccessResponse]:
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
        AsyncHttpResponse[SuccessResponse]
            Success
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/history",
            method="GET",
            params={
                "symbol": symbol,
                "lastTime": last_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SuccessResponse,
                    parse_obj_as(
                        type_=SuccessResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_orderbook_market_data(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OrderbookResponse]:
        """
        This endpoint returns the entire non-cumulative order book of currently listed Futures contracts.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OrderbookResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/orderbook",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderbookResponse,
                    parse_obj_as(
                        type_=OrderbookResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_tickers_market_data(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TickersResponse]:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TickersResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/tickers",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TickersResponse,
                    parse_obj_as(
                        type_=TickersResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_tickers_by_symbol_market_data(
        self, symbol: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TickersItems]:
        """
        This endpoint returns current market data for all currently listed Futures contracts and indices.

        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TickersItems]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/tickers/{encode_path_param(symbol)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TickersItems,
                    parse_obj_as(
                        type_=TickersItems,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_instrument_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InstrumentsResponse]:
        """
        This endpoint returns specifications for all currently listed Futures contracts and indices.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InstrumentsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/instruments",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InstrumentsResponse,
                    parse_obj_as(
                        type_=InstrumentsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_instrument_status_list_instrument_details(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[InstrumentStatusResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[InstrumentStatusResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/instruments/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    InstrumentStatusResponse,
                    parse_obj_as(
                        type_=InstrumentStatusResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_instrument_status_instrument_details(
        self, tradeable: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[TradeableResponse]:
        """
        Parameters
        ----------
        tradeable : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[TradeableResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/instruments/{encode_path_param(tradeable)}/status",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    TradeableResponse,
                    parse_obj_as(
                        type_=TradeableResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_fee_schedules_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FeeResponse]:
        """
        This endpoint lists all fee schedules.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeeResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/feeschedules",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeeResponse,
                    parse_obj_as(
                        type_=FeeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_fee_schedules_volumes_fee_schedules(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[FeeVolumeResponse]:
        """
        Returns your fee schedule volumes for each fee schedule.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FeeVolumeResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/feeschedules/volumes",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    FeeVolumeResponse,
                    parse_obj_as(
                        type_=FeeVolumeResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_wallets_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AccountsResponse]:
        """
        This endpoint returns key information relating to all your accounts which may either be cash accounts or margin accounts. This includes digital asset balances, instrument balances, margin requirements, margin trigger estimates and auxiliary information such as available funds, PnL of open positions and portfolio value.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AccountsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/accounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AccountsResponse,
                    parse_obj_as(
                        type_=AccountsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_open_positions_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OpenPositionsResponse]:
        """
        This endpoint returns the size and average entry price of all open positions in Futures contracts. This includes Futures contracts that have matured but have not yet been settled.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OpenPositionsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/openpositions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenPositionsResponse,
                    parse_obj_as(
                        type_=OpenPositionsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_position_percentile_account_information(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PositionResponse]:
        """
        This endpoint returns the percentile of the open position in case of unwinding.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PositionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/unwindqueue",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PositionResponse,
                    parse_obj_as(
                        type_=PositionResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def batch_order_management_order_management(
        self,
        *,
        process_before: typing.Optional[str] = OMIT,
        json: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[BatchOrderResponse]:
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
        AsyncHttpResponse[BatchOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/batchorder",
            method="POST",
            json={
                "processBefore": process_before,
                "json": json,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    BatchOrderResponse,
                    parse_obj_as(
                        type_=BatchOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def batch_order_cancel_order_management(
        self, *, symbol: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CancelOrderResponse]:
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
        AsyncHttpResponse[CancelOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelallorders",
            method="POST",
            json={
                "symbol": symbol,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelOrderResponse,
                    parse_obj_as(
                        type_=CancelOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def dead_mans_switch_order_management(
        self, *, timeout: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[DeadManSwitchResponse]:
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
        AsyncHttpResponse[DeadManSwitchResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelallordersafter",
            method="POST",
            json={
                "timeout": timeout,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    DeadManSwitchResponse,
                    parse_obj_as(
                        type_=DeadManSwitchResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def cancel_order_order_management(
        self,
        *,
        order_id: typing.Optional[str] = OMIT,
        cli_ord_id: typing.Optional[str] = OMIT,
        process_before: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CancelResponse]:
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
        AsyncHttpResponse[CancelResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/cancelorder",
            method="POST",
            json={
                "order_id": order_id,
                "cliOrdId": cli_ord_id,
                "processBefore": process_before,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CancelResponse,
                    parse_obj_as(
                        type_=CancelResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[EditOrderResponse]:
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
        AsyncHttpResponse[EditOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/editorder",
            method="POST",
            json={
                "processBefore": process_before,
                "orderId": order_id,
                "cliOrdId": cli_ord_id,
                "size": size,
                "limitPrice": limit_price,
                "stopPrice": stop_price,
                "trailingStopMaxDeviation": trailing_stop_max_deviation,
                "trailingStopDeviationUnit": trailing_stop_deviation_unit,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EditOrderResponse,
                    parse_obj_as(
                        type_=EditOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def open_order_order_management(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OpenOrderResponse]:
        """
        This endpoint returns information on all open orders for all Futures contracts.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OpenOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/openorders",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OpenOrderResponse,
                    parse_obj_as(
                        type_=OpenOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[SendOrderResponse]:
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
        AsyncHttpResponse[SendOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/sendorder",
            method="POST",
            json={
                "processBefore": process_before,
                "orderType": order_type,
                "symbol": symbol,
                "side": side,
                "size": size,
                "limitPrice": limit_price,
                "stopPrice": stop_price,
                "cliOrdId": cli_ord_id,
                "triggerSignal": trigger_signal,
                "reduceOnly": reduce_only,
                "trailingStopMaxDeviation": trailing_stop_max_deviation,
                "trailingStopDeviationUnit": trailing_stop_deviation_unit,
                "limitPriceOffsetValue": limit_price_offset_value,
                "limitPriceOffsetUnit": limit_price_offset_unit,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SendOrderResponse,
                    parse_obj_as(
                        type_=SendOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_specific_orders_status_order_management(
        self,
        *,
        order_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        cli_ord_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrderResponse]:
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
        AsyncHttpResponse[OrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/orders/status",
            method="POST",
            json={
                "orderIds": order_ids,
                "cliOrdIds": cli_ord_ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderResponse,
                    parse_obj_as(
                        type_=OrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_initial_margin_requirements_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginRequestOrderType,
        symbol: str,
        side: GetDerivativesApiV3InitialmarginRequestSide,
        size: float,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[OrderMarginResponse]:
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
        AsyncHttpResponse[OrderMarginResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/initialmargin",
            method="GET",
            params={
                "orderType": order_type,
                "symbol": symbol,
                "side": side,
                "size": size,
                "limitPrice": limit_price,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OrderMarginResponse,
                    parse_obj_as(
                        type_=OrderMarginResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_maximum_order_size_order_management(
        self,
        *,
        order_type: GetDerivativesApiV3InitialmarginMaxordersizeRequestOrderType,
        symbol: str,
        limit_price: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[MaxOrderResponse]:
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
        AsyncHttpResponse[MaxOrderResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/initialmargin/maxordersize",
            method="GET",
            params={
                "orderType": order_type,
                "symbol": symbol,
                "limitPrice": limit_price,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    MaxOrderResponse,
                    parse_obj_as(
                        type_=MaxOrderResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def subaccount_status_subaccounts(
        self, subaccount_uid: str, *, trading_enabled: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[bool]:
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
        AsyncHttpResponse[bool]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"derivatives/api/v3/subaccount/{encode_path_param(subaccount_uid)}/trading-enabled",
            method="PUT",
            params={
                "tradingEnabled": trading_enabled,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    bool,
                    parse_obj_as(
                        type_=bool,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_subaccounts_subaccounts(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[SubaccountsResponse]:
        """
        Return information about subaccounts, including balances and UIDs.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[SubaccountsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/subaccounts",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    SubaccountsResponse,
                    parse_obj_as(
                        type_=SubaccountsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def initiate_wallet_transfer_transfers(
        self,
        *,
        from_account: str,
        to_account: str,
        unit: str,
        amount: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneralResponse]:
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
        AsyncHttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/transfer",
            method="POST",
            json={
                "fromAccount": from_account,
                "toAccount": to_account,
                "unit": unit,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[GeneralResponse]:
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
        AsyncHttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/transfer/subaccount",
            method="POST",
            json={
                "fromUser": from_user,
                "toUser": to_user,
                "fromAccount": from_account,
                "toAccount": to_account,
                "unit": unit,
                "amount": amount,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def initiate_withdrawal_to_spot_wallet_transfers(
        self,
        *,
        currency: str,
        amount: str,
        source_wallet: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneralResponse]:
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
        AsyncHttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/withdrawal",
            method="POST",
            json={
                "currency": currency,
                "amount": amount,
                "sourceWallet": source_wallet,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def this_endpoint_returns_information_on_currently_active_assignment_programs_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3AssignmentprogramCurrentResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3AssignmentprogramCurrentResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/current",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3AssignmentprogramCurrentResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3AssignmentprogramCurrentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[PostDerivativesApiV3AssignmentprogramAddResponse]:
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
        AsyncHttpResponse[PostDerivativesApiV3AssignmentprogramAddResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/add",
            method="POST",
            json={
                "contractType": contract_type,
                "contract": contract,
                "maxSize": max_size,
                "maxPosition": max_position,
                "acceptLong": accept_long,
                "acceptShort": accept_short,
                "timeFrame": time_frame,
                "enabled": enabled,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostDerivativesApiV3AssignmentprogramAddResponse,
                    parse_obj_as(
                        type_=PostDerivativesApiV3AssignmentprogramAddResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def deletes_an_assignment_program_preference_assignment_program(
        self, *, id: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[PostDerivativesApiV3AssignmentprogramDeleteResponse]:
        """
        Parameters
        ----------
        id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PostDerivativesApiV3AssignmentprogramDeleteResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/delete",
            method="POST",
            json={
                "id": id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PostDerivativesApiV3AssignmentprogramDeleteResponse,
                    parse_obj_as(
                        type_=PostDerivativesApiV3AssignmentprogramDeleteResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def lists_all_changes_in_assignment_program_preferences_assignment_program(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3AssignmentprogramHistoryResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3AssignmentprogramHistoryResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/assignmentprogram/history",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3AssignmentprogramHistoryResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3AssignmentprogramHistoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def pnlpreferences_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3PnlpreferencesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3PnlpreferencesResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/pnlpreferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3PnlpreferencesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3PnlpreferencesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_pnl_currency_multi_collateral(
        self,
        *,
        symbol: typing.Optional[str] = OMIT,
        preference: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GeneralResponse]:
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
        AsyncHttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/pnlpreferences",
            method="PUT",
            json={
                "symbol": symbol,
                "preference": preference,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_the_leverage_setting_for_a_market_multi_collateral(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3LeveragepreferencesResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3LeveragepreferencesResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/leveragepreferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3LeveragepreferencesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3LeveragepreferencesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_the_leverage_setting_for_a_market_multi_collateral(
        self, *, symbol: str, max_leverage: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GeneralResponse]:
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
        AsyncHttpResponse[GeneralResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/leveragepreferences",
            method="PUT",
            params={
                "symbol": symbol,
                "maxLeverage": max_leverage,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GeneralResponse,
                    parse_obj_as(
                        type_=GeneralResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def platefroms_notifications_general(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3NotificationsResponse]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3NotificationsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/notifications",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3NotificationsResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3NotificationsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_your_fills_historical_data(
        self, *, last_fill_time: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3FillsResponse]:
        """
        This endpoint returns information on your filled orders for all futures contracts.

        Parameters
        ----------
        last_fill_time : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3FillsResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/fills",
            method="GET",
            params={
                "lastFillTime": last_fill_time,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3FillsResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3FillsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def historical_funding_rates(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3HistoricalfundingratesResponse]:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3HistoricalfundingratesResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/historicalfundingrates",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3HistoricalfundingratesResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3HistoricalfundingratesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_current_self_trade_strategy(
        self, *, symbol: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[GetDerivativesApiV3SelfTradeStrategyResponse]:
        """
        Parameters
        ----------
        symbol : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetDerivativesApiV3SelfTradeStrategyResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/self-trade-strategy",
            method="GET",
            params={
                "symbol": symbol,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetDerivativesApiV3SelfTradeStrategyResponse,
                    parse_obj_as(
                        type_=GetDerivativesApiV3SelfTradeStrategyResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_self_trade_strategy(
        self,
        *,
        startegy: PutDerivativesApiV3SelfTradeStrategyRequestStartegy,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PutDerivativesApiV3SelfTradeStrategyResponse]:
        """
        Parameters
        ----------
        startegy : PutDerivativesApiV3SelfTradeStrategyRequestStartegy

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PutDerivativesApiV3SelfTradeStrategyResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "derivatives/api/v3/self-trade-strategy",
            method="PUT",
            params={
                "startegy": startegy,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    PutDerivativesApiV3SelfTradeStrategyResponse,
                    parse_obj_as(
                        type_=PutDerivativesApiV3SelfTradeStrategyResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        ErrorResponse,
                        parse_obj_as(
                            type_=ErrorResponse,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
