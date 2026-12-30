

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetricClient, RawMetricClient
from .types.delete_metric_api_v1metrics_metric_id_delete_response import DeleteMetricApiV1MetricsMetricIdDeleteResponse


class MetricClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetricClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetricClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetricClient
        """
        return self._raw_client

    def get_all_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all metrics from the database.

        Args:
            metric_service (MetricService): The service responsible for retrieving metrics.

        Returns:
            list[str]: A list of all metrics.

        Raises:
            HTTPException: An error with status code 404 if no metrics are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.metric.get_all_metrics()
        """
        _response = self._raw_client.get_all_metrics(request_options=request_options)
        return _response.data

    def delete_metric(
        self, metric_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteMetricApiV1MetricsMetricIdDeleteResponse:
        """
        Delete a metric from the database by its ID.

        Args:
            metric_id (str): The unique identifier of the metric to delete.
            metric_service (MetricService): The service responsible for deleting the metric.

        Returns:
            dict[str, str] | tuple[dict[str, str], int]: A message indicating the successful deletion of the metric,
            or an HTTPException with an appropriate status code.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        metric_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteMetricApiV1MetricsMetricIdDeleteResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.metric.delete_metric(
            metric_id="metric_id",
        )
        """
        _response = self._raw_client.delete_metric(metric_id, request_options=request_options)
        return _response.data


class AsyncMetricClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetricClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetricClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetricClient
        """
        return self._raw_client

    async def get_all_metrics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[typing.Dict[str, typing.Any]]:
        """
        Retrieve all metrics from the database.

        Args:
            metric_service (MetricService): The service responsible for retrieving metrics.

        Returns:
            list[str]: A list of all metrics.

        Raises:
            HTTPException: An error with status code 404 if no metrics are found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[typing.Dict[str, typing.Any]]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metric.get_all_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_metrics(request_options=request_options)
        return _response.data

    async def delete_metric(
        self, metric_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteMetricApiV1MetricsMetricIdDeleteResponse:
        """
        Delete a metric from the database by its ID.

        Args:
            metric_id (str): The unique identifier of the metric to delete.
            metric_service (MetricService): The service responsible for deleting the metric.

        Returns:
            dict[str, str] | tuple[dict[str, str], int]: A message indicating the successful deletion of the metric,
            or an HTTPException with an appropriate status code.

        Raises:
            HTTPException: An error with status code 404 if the metric is not found.
                           An error with status code 400 if there is a validation error.
                           An error with status code 500 for any other server-side error.

        Parameters
        ----------
        metric_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteMetricApiV1MetricsMetricIdDeleteResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.metric.delete_metric(
                metric_id="metric_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_metric(metric_id, request_options=request_options)
        return _response.data
