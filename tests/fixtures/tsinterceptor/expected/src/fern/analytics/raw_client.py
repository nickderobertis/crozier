

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.datetime_utils import serialize_datetime
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..errors.bad_request_error import BadRequestError
from ..errors.internal_server_error import InternalServerError
from ..types.aggregate_response import AggregateResponse
from .types.get_analytics_alerts_aggregate_request_dimension import GetAnalyticsAlertsAggregateRequestDimension
from .types.get_analytics_alerts_aggregate_response import GetAnalyticsAlertsAggregateResponse
from .types.get_analytics_alerts_time_series_request_dimension import GetAnalyticsAlertsTimeSeriesRequestDimension
from .types.get_analytics_alerts_time_series_request_time_unit import GetAnalyticsAlertsTimeSeriesRequestTimeUnit
from .types.get_analytics_alerts_time_series_response import GetAnalyticsAlertsTimeSeriesResponse
from .types.get_analytics_dimensions_request_dimension_item import GetAnalyticsDimensionsRequestDimensionItem
from .types.get_analytics_messages_time_series_request_dimension import GetAnalyticsMessagesTimeSeriesRequestDimension
from .types.get_analytics_messages_time_series_request_time_unit import GetAnalyticsMessagesTimeSeriesRequestTimeUnit
from .types.get_analytics_messages_time_series_response import GetAnalyticsMessagesTimeSeriesResponse
from pydantic import ValidationError


class RawAnalyticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def message_time_series(
        self,
        *,
        dimension: GetAnalyticsMessagesTimeSeriesRequestDimension,
        time_unit: GetAnalyticsMessagesTimeSeriesRequestTimeUnit,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAnalyticsMessagesTimeSeriesResponse]:
        """
        The dimension query parameter accepts payloadMethod, payloadToolName, userId, source,
        payloadSource, or aliases method, toolName, serverName (mapped to payload fields).

        Parameters
        ----------
        dimension : GetAnalyticsMessagesTimeSeriesRequestDimension

        time_unit : GetAnalyticsMessagesTimeSeriesRequestTimeUnit

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAnalyticsMessagesTimeSeriesResponse]
            timeSeries payload
        """
        _response = self._client_wrapper.httpx_client.request(
            "analytics/messages/timeSeries",
            method="GET",
            params={
                "dimension": dimension,
                "timeUnit": time_unit,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "interceptorId": interceptor_id,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsMessagesTimeSeriesResponse,
                    parse_obj_as(
                        type_=GetAnalyticsMessagesTimeSeriesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def message_aggregates(
        self,
        *,
        dimension: str,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AggregateResponse]:
        """
        Same dimension names and aliases as time series; optional startTime and endTime filters.

        Parameters
        ----------
        dimension : str

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AggregateResponse]
            aggregate payload
        """
        _response = self._client_wrapper.httpx_client.request(
            "analytics/messages/aggregate",
            method="GET",
            params={
                "dimension": dimension,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AggregateResponse,
                    parse_obj_as(
                        type_=AggregateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def alert_time_series(
        self,
        *,
        dimension: GetAnalyticsAlertsTimeSeriesRequestDimension,
        time_unit: GetAnalyticsAlertsTimeSeriesRequestTimeUnit,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAnalyticsAlertsTimeSeriesResponse]:
        """
        Parameters
        ----------
        dimension : GetAnalyticsAlertsTimeSeriesRequestDimension

        time_unit : GetAnalyticsAlertsTimeSeriesRequestTimeUnit

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAnalyticsAlertsTimeSeriesResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            "analytics/alerts/timeSeries",
            method="GET",
            params={
                "dimension": dimension,
                "timeUnit": time_unit,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsAlertsTimeSeriesResponse,
                    parse_obj_as(
                        type_=GetAnalyticsAlertsTimeSeriesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def alert_aggregates(
        self,
        *,
        dimension: GetAnalyticsAlertsAggregateRequestDimension,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetAnalyticsAlertsAggregateResponse]:
        """
        Parameters
        ----------
        dimension : GetAnalyticsAlertsAggregateRequestDimension

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[GetAnalyticsAlertsAggregateResponse]
        """
        _response = self._client_wrapper.httpx_client.request(
            "analytics/alerts/aggregate",
            method="GET",
            params={
                "dimension": dimension,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsAlertsAggregateResponse,
                    parse_obj_as(
                        type_=GetAnalyticsAlertsAggregateResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    def dimension_values_for_filters(
        self,
        *,
        dimension: typing.Optional[
            typing.Union[
                GetAnalyticsDimensionsRequestDimensionItem, typing.Sequence[GetAnalyticsDimensionsRequestDimensionItem]
            ]
        ] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.Dict[str, typing.Any]]:
        """
        Repeat the dimension query parameter for each axis. Supported values are userId, source,
        payloadSource, payloadMethod, payloadToolName, policyId, conditionName, seen, and severity.

        Parameters
        ----------
        dimension : typing.Optional[typing.Union[GetAnalyticsDimensionsRequestDimensionItem, typing.Sequence[GetAnalyticsDimensionsRequestDimensionItem]]]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.Dict[str, typing.Any]]
        """
        _response = self._client_wrapper.httpx_client.request(
            "analytics/dimensions",
            method="GET",
            params={
                "dimension": dimension,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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


class AsyncRawAnalyticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def message_time_series(
        self,
        *,
        dimension: GetAnalyticsMessagesTimeSeriesRequestDimension,
        time_unit: GetAnalyticsMessagesTimeSeriesRequestTimeUnit,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        interceptor_id: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetAnalyticsMessagesTimeSeriesResponse]:
        """
        The dimension query parameter accepts payloadMethod, payloadToolName, userId, source,
        payloadSource, or aliases method, toolName, serverName (mapped to payload fields).

        Parameters
        ----------
        dimension : GetAnalyticsMessagesTimeSeriesRequestDimension

        time_unit : GetAnalyticsMessagesTimeSeriesRequestTimeUnit

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        interceptor_id : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAnalyticsMessagesTimeSeriesResponse]
            timeSeries payload
        """
        _response = await self._client_wrapper.httpx_client.request(
            "analytics/messages/timeSeries",
            method="GET",
            params={
                "dimension": dimension,
                "timeUnit": time_unit,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "interceptorId": interceptor_id,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsMessagesTimeSeriesResponse,
                    parse_obj_as(
                        type_=GetAnalyticsMessagesTimeSeriesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def message_aggregates(
        self,
        *,
        dimension: str,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AggregateResponse]:
        """
        Same dimension names and aliases as time series; optional startTime and endTime filters.

        Parameters
        ----------
        dimension : str

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AggregateResponse]
            aggregate payload
        """
        _response = await self._client_wrapper.httpx_client.request(
            "analytics/messages/aggregate",
            method="GET",
            params={
                "dimension": dimension,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AggregateResponse,
                    parse_obj_as(
                        type_=AggregateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def alert_time_series(
        self,
        *,
        dimension: GetAnalyticsAlertsTimeSeriesRequestDimension,
        time_unit: GetAnalyticsAlertsTimeSeriesRequestTimeUnit,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetAnalyticsAlertsTimeSeriesResponse]:
        """
        Parameters
        ----------
        dimension : GetAnalyticsAlertsTimeSeriesRequestDimension

        time_unit : GetAnalyticsAlertsTimeSeriesRequestTimeUnit

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAnalyticsAlertsTimeSeriesResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "analytics/alerts/timeSeries",
            method="GET",
            params={
                "dimension": dimension,
                "timeUnit": time_unit,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsAlertsTimeSeriesResponse,
                    parse_obj_as(
                        type_=GetAnalyticsAlertsTimeSeriesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def alert_aggregates(
        self,
        *,
        dimension: GetAnalyticsAlertsAggregateRequestDimension,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        payload_source: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetAnalyticsAlertsAggregateResponse]:
        """
        Parameters
        ----------
        dimension : GetAnalyticsAlertsAggregateRequestDimension

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        payload_source : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[GetAnalyticsAlertsAggregateResponse]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "analytics/alerts/aggregate",
            method="GET",
            params={
                "dimension": dimension,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
                "payloadSource": payload_source,
                "payloadToolName": payload_tool_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetAnalyticsAlertsAggregateResponse,
                    parse_obj_as(
                        type_=GetAnalyticsAlertsAggregateResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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

    async def dimension_values_for_filters(
        self,
        *,
        dimension: typing.Optional[
            typing.Union[
                GetAnalyticsDimensionsRequestDimensionItem, typing.Sequence[GetAnalyticsDimensionsRequestDimensionItem]
            ]
        ] = None,
        user_id: typing.Optional[str] = None,
        source: typing.Optional[str] = None,
        payload_source: typing.Optional[str] = None,
        payload_method: typing.Optional[str] = None,
        payload_tool_name: typing.Optional[str] = None,
        policy_id: typing.Optional[int] = None,
        condition_name: typing.Optional[str] = None,
        seen: typing.Optional[bool] = None,
        severity: typing.Optional[int] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.Dict[str, typing.Any]]:
        """
        Repeat the dimension query parameter for each axis. Supported values are userId, source,
        payloadSource, payloadMethod, payloadToolName, policyId, conditionName, seen, and severity.

        Parameters
        ----------
        dimension : typing.Optional[typing.Union[GetAnalyticsDimensionsRequestDimensionItem, typing.Sequence[GetAnalyticsDimensionsRequestDimensionItem]]]

        user_id : typing.Optional[str]

        source : typing.Optional[str]

        payload_source : typing.Optional[str]

        payload_method : typing.Optional[str]

        payload_tool_name : typing.Optional[str]

        policy_id : typing.Optional[int]

        condition_name : typing.Optional[str]

        seen : typing.Optional[bool]

        severity : typing.Optional[int]

        start_time : typing.Optional[dt.datetime]

        end_time : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.Dict[str, typing.Any]]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "analytics/dimensions",
            method="GET",
            params={
                "dimension": dimension,
                "userId": user_id,
                "source": source,
                "payloadSource": payload_source,
                "payloadMethod": payload_method,
                "payloadToolName": payload_tool_name,
                "policyId": policy_id,
                "conditionName": condition_name,
                "seen": seen,
                "severity": severity,
                "startTime": serialize_datetime(start_time) if start_time is not None else None,
                "endTime": serialize_datetime(end_time) if end_time is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.Dict[str, typing.Any],
                    parse_obj_as(
                        type_=typing.Dict[str, typing.Any],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 500:
                raise InternalServerError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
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
