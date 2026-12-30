

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawMetricsResourceClient, RawMetricsResourceClient


class MetricsResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMetricsResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMetricsResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMetricsResourceClient
        """
        return self._raw_client

    def get_metrics(
        self,
        *,
        accept_encoding: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Get all HTC Metrics for a workspace

        Parameters
        ----------
        accept_encoding : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.metrics_resource.get_metrics()
        """
        _response = self._raw_client.get_metrics(accept_encoding=accept_encoding, request_options=request_options)
        return _response.data


class AsyncMetricsResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMetricsResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMetricsResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMetricsResourceClient
        """
        return self._raw_client

    async def get_metrics(
        self,
        *,
        accept_encoding: typing.Optional[typing.Sequence[str]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> str:
        """
        Get all HTC Metrics for a workspace

        Parameters
        ----------
        accept_encoding : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        str
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.metrics_resource.get_metrics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_metrics(accept_encoding=accept_encoding, request_options=request_options)
        return _response.data
