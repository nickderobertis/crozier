

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.aggregate_response import AggregateResponse
from .raw_client import AsyncRawAnalyticsClient, RawAnalyticsClient
from .types.get_analytics_alerts_aggregate_request_dimension import GetAnalyticsAlertsAggregateRequestDimension
from .types.get_analytics_alerts_aggregate_response import GetAnalyticsAlertsAggregateResponse
from .types.get_analytics_alerts_time_series_request_dimension import GetAnalyticsAlertsTimeSeriesRequestDimension
from .types.get_analytics_alerts_time_series_request_time_unit import GetAnalyticsAlertsTimeSeriesRequestTimeUnit
from .types.get_analytics_alerts_time_series_response import GetAnalyticsAlertsTimeSeriesResponse
from .types.get_analytics_dimensions_request_dimension_item import GetAnalyticsDimensionsRequestDimensionItem
from .types.get_analytics_messages_time_series_request_dimension import GetAnalyticsMessagesTimeSeriesRequestDimension
from .types.get_analytics_messages_time_series_request_time_unit import GetAnalyticsMessagesTimeSeriesRequestTimeUnit
from .types.get_analytics_messages_time_series_response import GetAnalyticsMessagesTimeSeriesResponse


class AnalyticsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAnalyticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAnalyticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAnalyticsClient
        """
        return self._raw_client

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
    ) -> GetAnalyticsMessagesTimeSeriesResponse:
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
        GetAnalyticsMessagesTimeSeriesResponse
            timeSeries payload

        Examples
        --------
        from fern.analytics import (
            GetAnalyticsMessagesTimeSeriesRequestDimension,
            GetAnalyticsMessagesTimeSeriesRequestTimeUnit,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.message_time_series(
            dimension=GetAnalyticsMessagesTimeSeriesRequestDimension.PAYLOAD_METHOD,
            time_unit=GetAnalyticsMessagesTimeSeriesRequestTimeUnit.HOUR,
        )
        """
        _response = self._raw_client.message_time_series(
            dimension=dimension,
            time_unit=time_unit,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            interceptor_id=interceptor_id,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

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
    ) -> AggregateResponse:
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
        AggregateResponse
            aggregate payload

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.message_aggregates(
            dimension="dimension",
        )
        """
        _response = self._raw_client.message_aggregates(
            dimension=dimension,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetAnalyticsAlertsTimeSeriesResponse:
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
        GetAnalyticsAlertsTimeSeriesResponse

        Examples
        --------
        from fern.analytics import (
            GetAnalyticsAlertsTimeSeriesRequestDimension,
            GetAnalyticsAlertsTimeSeriesRequestTimeUnit,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.alert_time_series(
            dimension=GetAnalyticsAlertsTimeSeriesRequestDimension.POLICY_ID,
            time_unit=GetAnalyticsAlertsTimeSeriesRequestTimeUnit.HOUR,
        )
        """
        _response = self._raw_client.alert_time_series(
            dimension=dimension,
            time_unit=time_unit,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetAnalyticsAlertsAggregateResponse:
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
        GetAnalyticsAlertsAggregateResponse

        Examples
        --------
        from fern.analytics import GetAnalyticsAlertsAggregateRequestDimension

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.alert_aggregates(
            dimension=GetAnalyticsAlertsAggregateRequestDimension.POLICY_ID,
        )
        """
        _response = self._raw_client.alert_aggregates(
            dimension=dimension,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]

        Examples
        --------
        from fern.analytics import GetAnalyticsDimensionsRequestDimensionItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.analytics.dimension_values_for_filters(
            dimension=[GetAnalyticsDimensionsRequestDimensionItem.USER_ID],
        )
        """
        _response = self._raw_client.dimension_values_for_filters(
            dimension=dimension,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data


class AsyncAnalyticsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAnalyticsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAnalyticsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAnalyticsClient
        """
        return self._raw_client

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
    ) -> GetAnalyticsMessagesTimeSeriesResponse:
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
        GetAnalyticsMessagesTimeSeriesResponse
            timeSeries payload

        Examples
        --------
        import asyncio

        from fern.analytics import (
            GetAnalyticsMessagesTimeSeriesRequestDimension,
            GetAnalyticsMessagesTimeSeriesRequestTimeUnit,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.message_time_series(
                dimension=GetAnalyticsMessagesTimeSeriesRequestDimension.PAYLOAD_METHOD,
                time_unit=GetAnalyticsMessagesTimeSeriesRequestTimeUnit.HOUR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.message_time_series(
            dimension=dimension,
            time_unit=time_unit,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            interceptor_id=interceptor_id,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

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
    ) -> AggregateResponse:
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
        AggregateResponse
            aggregate payload

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.message_aggregates(
                dimension="dimension",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.message_aggregates(
            dimension=dimension,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetAnalyticsAlertsTimeSeriesResponse:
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
        GetAnalyticsAlertsTimeSeriesResponse

        Examples
        --------
        import asyncio

        from fern.analytics import (
            GetAnalyticsAlertsTimeSeriesRequestDimension,
            GetAnalyticsAlertsTimeSeriesRequestTimeUnit,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.alert_time_series(
                dimension=GetAnalyticsAlertsTimeSeriesRequestDimension.POLICY_ID,
                time_unit=GetAnalyticsAlertsTimeSeriesRequestTimeUnit.HOUR,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.alert_time_series(
            dimension=dimension,
            time_unit=time_unit,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> GetAnalyticsAlertsAggregateResponse:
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
        GetAnalyticsAlertsAggregateResponse

        Examples
        --------
        import asyncio

        from fern.analytics import GetAnalyticsAlertsAggregateRequestDimension

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.alert_aggregates(
                dimension=GetAnalyticsAlertsAggregateRequestDimension.POLICY_ID,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.alert_aggregates(
            dimension=dimension,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            payload_source=payload_source,
            payload_tool_name=payload_tool_name,
            request_options=request_options,
        )
        return _response.data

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
    ) -> typing.Dict[str, typing.Any]:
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
        typing.Dict[str, typing.Any]

        Examples
        --------
        import asyncio

        from fern.analytics import GetAnalyticsDimensionsRequestDimensionItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.analytics.dimension_values_for_filters(
                dimension=[GetAnalyticsDimensionsRequestDimensionItem.USER_ID],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.dimension_values_for_filters(
            dimension=dimension,
            user_id=user_id,
            source=source,
            payload_source=payload_source,
            payload_method=payload_method,
            payload_tool_name=payload_tool_name,
            policy_id=policy_id,
            condition_name=condition_name,
            seen=seen,
            severity=severity,
            start_time=start_time,
            end_time=end_time,
            request_options=request_options,
        )
        return _response.data
