

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_attempt_metrics_request_dimensions import GetAttemptMetricsRequestDimensions
from ..types.get_attempt_metrics_request_filters_destination_type import GetAttemptMetricsRequestFiltersDestinationType
from ..types.get_attempt_metrics_request_filters_status import GetAttemptMetricsRequestFiltersStatus
from ..types.get_event_metrics_request_dimensions import GetEventMetricsRequestDimensions
from ..types.metrics_response import MetricsResponse
from .raw_client import AsyncRawMetricsClient, RawMetricsClient
from .types.get_attempt_metrics_request_filters_manual import GetAttemptMetricsRequestFiltersManual
from .types.get_attempt_metrics_request_measures import GetAttemptMetricsRequestMeasures
from .types.get_attempt_metrics_request_time import GetAttemptMetricsRequestTime
from .types.get_event_metrics_request_measures import GetEventMetricsRequestMeasures
from .types.get_event_metrics_request_time import GetEventMetricsRequestTime


class MetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetricsClient
        """
        return self._raw_client

    def get_event_metrics(
        self,
        *,
        time: GetEventMetricsRequestTime,
        measures: GetEventMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetEventMetricsRequestDimensions] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsResponse:
        """
        Returns aggregated event publish metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `rate`

        **Dimensions:** `tenant_id` (admin-only), `topic`, `destination_id`

        **Filters:** `tenant_id` (admin-only), `topic`, `destination_id`

        Parameters
        ----------
        time : GetEventMetricsRequestTime
            Time range for the metrics query.

        measures : GetEventMetricsRequestMeasures
            Measures to compute. At least one required. `rate` is events/second throughput. Use bracket notation for multiple values (e.g., `measures[0]=count`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetEventMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=topic&dimensions[1]=destination_id`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Aggregated event metrics.

        Examples
        --------
        import datetime

        from fern.metrics import (
            GetEventMetricsRequestMeasuresZero,
            GetEventMetricsRequestTime,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.metrics.get_event_metrics(
            time=GetEventMetricsRequestTime(
                start=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            ),
            measures=GetEventMetricsRequestMeasuresZero.COUNT,
        )
        """
        _response = self._raw_client.get_event_metrics(
            time=time,
            measures=measures,
            granularity=granularity,
            dimensions=dimensions,
            filters_topic=filters_topic,
            filters_destination_id=filters_destination_id,
            filters_tenant_id=filters_tenant_id,
            request_options=request_options,
        )
        return _response.data

    def get_attempt_metrics(
        self,
        *,
        time: GetAttemptMetricsRequestTime,
        measures: GetAttemptMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetAttemptMetricsRequestDimensions] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_type: typing.Optional[GetAttemptMetricsRequestFiltersDestinationType] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_status: typing.Optional[GetAttemptMetricsRequestFiltersStatus] = None,
        filters_code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_manual: typing.Optional[GetAttemptMetricsRequestFiltersManual] = None,
        filters_attempt_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsResponse:
        """
        Returns aggregated delivery attempt metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `successful_count`, `failed_count`, `error_rate`,
        `first_attempt_count`, `retry_count`, `manual_retry_count`, `avg_attempt_number`,
        `rate`, `successful_rate`, `failed_rate`

        **Dimensions:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        **Filters:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        Parameters
        ----------
        time : GetAttemptMetricsRequestTime
            Time range for the metrics query.

        measures : GetAttemptMetricsRequestMeasures
            Measures to compute. At least one required. Rate measures (`rate`, `successful_rate`, `failed_rate`) are throughput in events/second. Use bracket notation for multiple values (e.g., `measures[0]=count&measures[1]=error_rate`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetAttemptMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=status&dimensions[1]=destination_id`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_destination_type : typing.Optional[GetAttemptMetricsRequestFiltersDestinationType]
            Filter by destination type(s). Use bracket notation for multiple values (e.g., `filters[destination_type][0]=webhook&filters[destination_type][1]=aws_sqs`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_status : typing.Optional[GetAttemptMetricsRequestFiltersStatus]
            Filter by attempt status(es). Use bracket notation for multiple values (e.g., `filters[status][0]=success&filters[status][1]=failed`).

        filters_code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP status code(s). Use bracket notation for multiple values (e.g., `filters[code][0]=200&filters[code][1]=500`).

        filters_manual : typing.Optional[GetAttemptMetricsRequestFiltersManual]
            Filter by manual retry flag.

        filters_attempt_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by attempt number(s). Use bracket notation for multiple values (e.g., `filters[attempt_number][0]=1&filters[attempt_number][1]=2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Aggregated attempt metrics.

        Examples
        --------
        import datetime

        from fern.metrics import (
            GetAttemptMetricsRequestMeasuresZero,
            GetAttemptMetricsRequestTime,
        )

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.metrics.get_attempt_metrics(
            time=GetAttemptMetricsRequestTime(
                start=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                end=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            ),
            measures=GetAttemptMetricsRequestMeasuresZero.COUNT,
        )
        """
        _response = self._raw_client.get_attempt_metrics(
            time=time,
            measures=measures,
            granularity=granularity,
            dimensions=dimensions,
            filters_destination_id=filters_destination_id,
            filters_destination_type=filters_destination_type,
            filters_topic=filters_topic,
            filters_status=filters_status,
            filters_code=filters_code,
            filters_manual=filters_manual,
            filters_attempt_number=filters_attempt_number,
            filters_tenant_id=filters_tenant_id,
            request_options=request_options,
        )
        return _response.data


class AsyncMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetricsClient
        """
        return self._raw_client

    async def get_event_metrics(
        self,
        *,
        time: GetEventMetricsRequestTime,
        measures: GetEventMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetEventMetricsRequestDimensions] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsResponse:
        """
        Returns aggregated event publish metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `rate`

        **Dimensions:** `tenant_id` (admin-only), `topic`, `destination_id`

        **Filters:** `tenant_id` (admin-only), `topic`, `destination_id`

        Parameters
        ----------
        time : GetEventMetricsRequestTime
            Time range for the metrics query.

        measures : GetEventMetricsRequestMeasures
            Measures to compute. At least one required. `rate` is events/second throughput. Use bracket notation for multiple values (e.g., `measures[0]=count`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetEventMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=topic&dimensions[1]=destination_id`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Aggregated event metrics.

        Examples
        --------
        import asyncio
        import datetime

        from fern.metrics import (
            GetEventMetricsRequestMeasuresZero,
            GetEventMetricsRequestTime,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.metrics.get_event_metrics(
                time=GetEventMetricsRequestTime(
                    start=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    end=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                ),
                measures=GetEventMetricsRequestMeasuresZero.COUNT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_event_metrics(
            time=time,
            measures=measures,
            granularity=granularity,
            dimensions=dimensions,
            filters_topic=filters_topic,
            filters_destination_id=filters_destination_id,
            filters_tenant_id=filters_tenant_id,
            request_options=request_options,
        )
        return _response.data

    async def get_attempt_metrics(
        self,
        *,
        time: GetAttemptMetricsRequestTime,
        measures: GetAttemptMetricsRequestMeasures,
        granularity: typing.Optional[str] = None,
        dimensions: typing.Optional[GetAttemptMetricsRequestDimensions] = None,
        filters_destination_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_destination_type: typing.Optional[GetAttemptMetricsRequestFiltersDestinationType] = None,
        filters_topic: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_status: typing.Optional[GetAttemptMetricsRequestFiltersStatus] = None,
        filters_code: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_manual: typing.Optional[GetAttemptMetricsRequestFiltersManual] = None,
        filters_attempt_number: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filters_tenant_id: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsResponse:
        """
        Returns aggregated delivery attempt metrics. Supports time bucketing via granularity,
        dimensional grouping, and filtering.

        **Measures:** `count`, `successful_count`, `failed_count`, `error_rate`,
        `first_attempt_count`, `retry_count`, `manual_retry_count`, `avg_attempt_number`,
        `rate`, `successful_rate`, `failed_rate`

        **Dimensions:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        **Filters:** `tenant_id` (admin-only), `destination_id`, `destination_type`, `topic`, `status`, `code`, `manual`, `attempt_number`

        Parameters
        ----------
        time : GetAttemptMetricsRequestTime
            Time range for the metrics query.

        measures : GetAttemptMetricsRequestMeasures
            Measures to compute. At least one required. Rate measures (`rate`, `successful_rate`, `failed_rate`) are throughput in events/second. Use bracket notation for multiple values (e.g., `measures[0]=count&measures[1]=error_rate`).

        granularity : typing.Optional[str]
            Time bucketing granularity. Pattern: `<number><unit>`.
            Units: `s` (1-60), `m` (1-60), `h` (1-24), `d` (1-31), `w` (1-4), `M` (1-12).
            When omitted, returns a single aggregate row per dimension combination.

        dimensions : typing.Optional[GetAttemptMetricsRequestDimensions]
            Dimensions to group results by. Use bracket notation for multiple values (e.g., `dimensions[0]=status&dimensions[1]=destination_id`).

        filters_destination_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by destination ID(s). Use bracket notation for multiple values (e.g., `filters[destination_id][0]=d1&filters[destination_id][1]=d2`).

        filters_destination_type : typing.Optional[GetAttemptMetricsRequestFiltersDestinationType]
            Filter by destination type(s). Use bracket notation for multiple values (e.g., `filters[destination_type][0]=webhook&filters[destination_type][1]=aws_sqs`).

        filters_topic : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by topic name(s). Use bracket notation for multiple values (e.g., `filters[topic][0]=user.created&filters[topic][1]=user.updated`).

        filters_status : typing.Optional[GetAttemptMetricsRequestFiltersStatus]
            Filter by attempt status(es). Use bracket notation for multiple values (e.g., `filters[status][0]=success&filters[status][1]=failed`).

        filters_code : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by HTTP status code(s). Use bracket notation for multiple values (e.g., `filters[code][0]=200&filters[code][1]=500`).

        filters_manual : typing.Optional[GetAttemptMetricsRequestFiltersManual]
            Filter by manual retry flag.

        filters_attempt_number : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by attempt number(s). Use bracket notation for multiple values (e.g., `filters[attempt_number][0]=1&filters[attempt_number][1]=2`).

        filters_tenant_id : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by tenant ID(s). Admin-only — rejected with 403 for JWT callers. Use bracket notation for multiple values (e.g., `filters[tenant_id][0]=t1&filters[tenant_id][1]=t2`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsResponse
            Aggregated attempt metrics.

        Examples
        --------
        import asyncio
        import datetime

        from fern.metrics import (
            GetAttemptMetricsRequestMeasuresZero,
            GetAttemptMetricsRequestTime,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.metrics.get_attempt_metrics(
                time=GetAttemptMetricsRequestTime(
                    start=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    end=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                ),
                measures=GetAttemptMetricsRequestMeasuresZero.COUNT,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_attempt_metrics(
            time=time,
            measures=measures,
            granularity=granularity,
            dimensions=dimensions,
            filters_destination_id=filters_destination_id,
            filters_destination_type=filters_destination_type,
            filters_topic=filters_topic,
            filters_status=filters_status,
            filters_code=filters_code,
            filters_manual=filters_manual,
            filters_attempt_number=filters_attempt_number,
            filters_tenant_id=filters_tenant_id,
            request_options=request_options,
        )
        return _response.data
