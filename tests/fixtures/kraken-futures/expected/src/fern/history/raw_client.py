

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
from ..errors.too_many_requests_error import TooManyRequestsError
from ..errors.unauthorized_error import UnauthorizedError
from ..types.error_response import ErrorResponse
from ..types.execution_response import ExecutionResponse
from .types.get_api_history_v3account_log_request_sort import GetApiHistoryV3AccountLogRequestSort
from .types.get_api_history_v3account_log_response import GetApiHistoryV3AccountLogResponse
from .types.get_api_history_v3executions_request_sort import GetApiHistoryV3ExecutionsRequestSort
from .types.get_api_history_v3market_tradeable_executions_request_sort import (
    GetApiHistoryV3MarketTradeableExecutionsRequestSort,
)
from .types.get_api_history_v3market_tradeable_orders_request_sort import (
    GetApiHistoryV3MarketTradeableOrdersRequestSort,
)
from .types.get_api_history_v3market_tradeable_price_request_sort import GetApiHistoryV3MarketTradeablePriceRequestSort
from .types.get_api_history_v3orders_request_sort import GetApiHistoryV3OrdersRequestSort
from .types.get_api_history_v3triggers_request_sort import GetApiHistoryV3TriggersRequestSort
from pydantic import ValidationError


class RawHistoryClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_execution_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3ExecutionsRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Lists executions/trades for authenticated account.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3ExecutionsRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/history/v3/executions",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    def get_order_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3OrdersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3OrdersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/history/v3/orders",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    def get_trigger_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3TriggersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3TriggersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/history/v3/triggers",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    def get_account_logs_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3AccountLogRequestSort] = None,
        info: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetApiHistoryV3AccountLogResponse]:
        """
        Lists account log entries, paged by timestamp or by ID.<br>To request entries by time range, use the since and before parameters. To request entries by ID range, use the from and to parameters. Any combination of since, before, from and to can be used to restrict the requested range of entries.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3AccountLogRequestSort]
            Determines the order of events in the response.

        info : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetApiHistoryV3AccountLogResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/history/v3/account-log",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "info": info,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiHistoryV3AccountLogResponse,
                    parse_obj_as(
                        type_=GetApiHistoryV3AccountLogResponse,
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

    def get_account_logs_csv_account_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[str]:
        """
        Lists recent account log entries in CSV format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[str]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            "api/history/v3/accountlogcsv",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    def get_public_execution_events_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/executions",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    def lists_order_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/orders",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    def lists_price_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/price",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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


class AsyncRawHistoryClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_execution_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3ExecutionsRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Lists executions/trades for authenticated account.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3ExecutionsRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/history/v3/executions",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    async def get_order_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3OrdersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3OrdersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/history/v3/orders",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    async def get_trigger_events_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3TriggersRequestSort] = None,
        continuation_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        tradeable: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3TriggersRequestSort]
            Determines the order of events in the response.

        continuation_token : typing.Optional[str]
            Continuation token from the Next-Continuation-Token header used to continue listing events.

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        tradeable : typing.Optional[str]
            If present, events of other tradeables are filtered out.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/history/v3/triggers",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continuation_token": continuation_token,
                "count": count,
                "tradeable": tradeable,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    async def get_account_logs_account_history(
        self,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3AccountLogRequestSort] = None,
        info: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetApiHistoryV3AccountLogResponse]:
        """
        Lists account log entries, paged by timestamp or by ID.<br>To request entries by time range, use the since and before parameters. To request entries by ID range, use the from and to parameters. Any combination of since, before, from and to can be used to restrict the requested range of entries.

        Parameters
        ----------
        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3AccountLogRequestSort]
            Determines the order of events in the response.

        info : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetApiHistoryV3AccountLogResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/history/v3/account-log",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "info": info,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetApiHistoryV3AccountLogResponse,
                    parse_obj_as(
                        type_=GetApiHistoryV3AccountLogResponse,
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

    async def get_account_logs_csv_account_history(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[str]:
        """
        Lists recent account log entries in CSV format.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[str]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            "api/history/v3/accountlogcsv",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    str,
                    parse_obj_as(
                        type_=str,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 401:
                raise UnauthorizedError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 429:
                raise TooManyRequestsError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        str,
                        parse_obj_as(
                            type_=str,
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

    async def get_public_execution_events_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableExecutionsRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/executions",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    async def lists_order_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeableOrdersRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/orders",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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

    async def lists_price_events_for_a_market_market_history(
        self,
        tradeable: str,
        *,
        since: typing.Optional[int] = None,
        before: typing.Optional[int] = None,
        sort: typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort] = None,
        continution_token: typing.Optional[str] = None,
        count: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ExecutionResponse]:
        """
        Parameters
        ----------
        tradeable : str

        since : typing.Optional[int]
            Timestamp in milliseconds to start listing events from.

        before : typing.Optional[int]
            Timestamp in milliseconds to stop listing events before.

        sort : typing.Optional[GetApiHistoryV3MarketTradeablePriceRequestSort]
            Determines the order of events in the response.

        continution_token : typing.Optional[str]

        count : typing.Optional[int]
            The maximum number of results to return. The upper bound is determined by a global limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ExecutionResponse]
            SUCCESSFUL REQUEST
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"api/history/v3/market/{encode_path_param(tradeable)}/price",
            method="GET",
            params={
                "since": since,
                "before": before,
                "sort": sort,
                "continution_token": continution_token,
                "count": count,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ExecutionResponse,
                    parse_obj_as(
                        type_=ExecutionResponse,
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
