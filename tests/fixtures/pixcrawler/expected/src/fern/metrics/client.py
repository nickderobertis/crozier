

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.metrics_summary import MetricsSummary
from ..types.processing_metric_response import ProcessingMetricResponse
from ..types.queue_metric_response import QueueMetricResponse
from ..types.resource_metric_response import ResourceMetricResponse
from .raw_client import AsyncRawMetricsClient, RawMetricsClient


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

    def get_processing_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        operation_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProcessingMetricResponse]:
        """
        Retrieve processing metrics with optional filters for job, user, time range, and operation type

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        user_id : typing.Optional[str]
            Filter by user ID

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        operation_type : typing.Optional[str]
            Filter by operation type

        status : typing.Optional[str]
            Filter by status

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProcessingMetricResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.get_processing_metrics()
        """
        _response = self._raw_client.get_processing_metrics(
            job_id=job_id,
            user_id=user_id,
            start_time=start_time,
            end_time=end_time,
            operation_type=operation_type,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def get_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        metric_type: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        hostname: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourceMetricResponse]:
        """
        Retrieve system resource usage metrics including CPU, memory, disk, and network

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        metric_type : typing.Optional[str]
            Filter by metric type

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        hostname : typing.Optional[str]
            Filter by hostname

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ResourceMetricResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.get_resource_metrics()
        """
        _response = self._raw_client.get_resource_metrics(
            job_id=job_id,
            metric_type=metric_type,
            start_time=start_time,
            end_time=end_time,
            hostname=hostname,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def collect_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        hostname: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourceMetricResponse]:
        """
        Trigger collection of current system resource metrics

        Parameters
        ----------
        job_id : typing.Optional[int]
            Associate metrics with job ID

        hostname : typing.Optional[str]
            Hostname for metrics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ResourceMetricResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.collect_resource_metrics()
        """
        _response = self._raw_client.collect_resource_metrics(
            job_id=job_id, hostname=hostname, request_options=request_options
        )
        return _response.data

    def get_queue_metrics(
        self,
        *,
        queue_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[QueueMetricResponse]:
        """
        Retrieve task queue depth and status metrics

        Parameters
        ----------
        queue_name : typing.Optional[str]
            Filter by queue name

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueMetricResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.get_queue_metrics()
        """
        _response = self._raw_client.get_queue_metrics(
            queue_name=queue_name,
            start_time=start_time,
            end_time=end_time,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    def get_latest_queue_status(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueueMetricResponse:
        """
        Retrieve the most recent status for a specific queue

        Parameters
        ----------
        queue_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueMetricResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.get_latest_queue_status(
            queue_name="queue_name",
        )
        """
        _response = self._raw_client.get_latest_queue_status(queue_name, request_options=request_options)
        return _response.data

    def get_metrics_summary(
        self,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsSummary:
        """
        Retrieve comprehensive metrics summary with aggregated statistics

        Parameters
        ----------
        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601). Defaults to 24 hours ago

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601). Defaults to now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsSummary
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.metrics.get_metrics_summary()
        """
        _response = self._raw_client.get_metrics_summary(
            start_time=start_time, end_time=end_time, request_options=request_options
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

    async def get_processing_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        user_id: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        operation_type: typing.Optional[str] = None,
        status: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ProcessingMetricResponse]:
        """
        Retrieve processing metrics with optional filters for job, user, time range, and operation type

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        user_id : typing.Optional[str]
            Filter by user ID

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        operation_type : typing.Optional[str]
            Filter by operation type

        status : typing.Optional[str]
            Filter by status

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ProcessingMetricResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.get_processing_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_processing_metrics(
            job_id=job_id,
            user_id=user_id,
            start_time=start_time,
            end_time=end_time,
            operation_type=operation_type,
            status=status,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def get_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        metric_type: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        hostname: typing.Optional[str] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourceMetricResponse]:
        """
        Retrieve system resource usage metrics including CPU, memory, disk, and network

        Parameters
        ----------
        job_id : typing.Optional[int]
            Filter by job ID

        metric_type : typing.Optional[str]
            Filter by metric type

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        hostname : typing.Optional[str]
            Filter by hostname

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ResourceMetricResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.get_resource_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resource_metrics(
            job_id=job_id,
            metric_type=metric_type,
            start_time=start_time,
            end_time=end_time,
            hostname=hostname,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def collect_resource_metrics(
        self,
        *,
        job_id: typing.Optional[int] = None,
        hostname: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[ResourceMetricResponse]:
        """
        Trigger collection of current system resource metrics

        Parameters
        ----------
        job_id : typing.Optional[int]
            Associate metrics with job ID

        hostname : typing.Optional[str]
            Hostname for metrics

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ResourceMetricResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.collect_resource_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.collect_resource_metrics(
            job_id=job_id, hostname=hostname, request_options=request_options
        )
        return _response.data

    async def get_queue_metrics(
        self,
        *,
        queue_name: typing.Optional[str] = None,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[QueueMetricResponse]:
        """
        Retrieve task queue depth and status metrics

        Parameters
        ----------
        queue_name : typing.Optional[str]
            Filter by queue name

        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601)

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601)

        limit : typing.Optional[int]
            Maximum number of records

        offset : typing.Optional[int]
            Number of records to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[QueueMetricResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.get_queue_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_queue_metrics(
            queue_name=queue_name,
            start_time=start_time,
            end_time=end_time,
            limit=limit,
            offset=offset,
            request_options=request_options,
        )
        return _response.data

    async def get_latest_queue_status(
        self, queue_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> QueueMetricResponse:
        """
        Retrieve the most recent status for a specific queue

        Parameters
        ----------
        queue_name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        QueueMetricResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.get_latest_queue_status(
                queue_name="queue_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_latest_queue_status(queue_name, request_options=request_options)
        return _response.data

    async def get_metrics_summary(
        self,
        *,
        start_time: typing.Optional[dt.datetime] = None,
        end_time: typing.Optional[dt.datetime] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsSummary:
        """
        Retrieve comprehensive metrics summary with aggregated statistics

        Parameters
        ----------
        start_time : typing.Optional[dt.datetime]
            Start of time range (ISO 8601). Defaults to 24 hours ago

        end_time : typing.Optional[dt.datetime]
            End of time range (ISO 8601). Defaults to now

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsSummary
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metrics.get_metrics_summary()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metrics_summary(
            start_time=start_time, end_time=end_time, request_options=request_options
        )
        return _response.data
