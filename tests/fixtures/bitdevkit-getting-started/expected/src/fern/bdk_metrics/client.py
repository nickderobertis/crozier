

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asp_net_metrics_snapshot_model import AspNetMetricsSnapshotModel
from ..types.asp_net_route_metrics_snapshot_model import AspNetRouteMetricsSnapshotModel
from ..types.dot_net_metrics_snapshot_model import DotNetMetricsSnapshotModel
from ..types.metrics_overview_snapshot_model import MetricsOverviewSnapshotModel
from ..types.metrics_snapshot_model import MetricsSnapshotModel
from .raw_client import AsyncRawBdkMetricsClient, RawBdkMetricsClient


class BdkMetricsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBdkMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBdkMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBdkMetricsClient
        """
        return self._raw_client

    def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.get()
        """
        _response = self._raw_client.get(request_options=request_options)
        return _response.data

    def getbdk(self, *, request_options: typing.Optional[RequestOptions] = None) -> MetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsSnapshotModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.getbdk()
        """
        _response = self._raw_client.getbdk(request_options=request_options)
        return _response.data

    def getdotnet(self, *, request_options: typing.Optional[RequestOptions] = None) -> DotNetMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DotNetMetricsSnapshotModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.getdotnet()
        """
        _response = self._raw_client.getdotnet(request_options=request_options)
        return _response.data

    def getaspnet(self, *, request_options: typing.Optional[RequestOptions] = None) -> AspNetMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AspNetMetricsSnapshotModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.getaspnet()
        """
        _response = self._raw_client.getaspnet(request_options=request_options)
        return _response.data

    def getaspnetroutes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AspNetRouteMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AspNetRouteMetricsSnapshotModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.getaspnetroutes()
        """
        _response = self._raw_client.getaspnetroutes(request_options=request_options)
        return _response.data

    def getoverview(self, *, request_options: typing.Optional[RequestOptions] = None) -> MetricsOverviewSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsOverviewSnapshotModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.bdk_metrics.getoverview()
        """
        _response = self._raw_client.getoverview(request_options=request_options)
        return _response.data


class AsyncBdkMetricsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBdkMetricsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBdkMetricsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBdkMetricsClient
        """
        return self._raw_client

    async def get(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.Dict[str, str]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, str]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.get()


        asyncio.run(main())
        """
        _response = await self._raw_client.get(request_options=request_options)
        return _response.data

    async def getbdk(self, *, request_options: typing.Optional[RequestOptions] = None) -> MetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsSnapshotModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.getbdk()


        asyncio.run(main())
        """
        _response = await self._raw_client.getbdk(request_options=request_options)
        return _response.data

    async def getdotnet(self, *, request_options: typing.Optional[RequestOptions] = None) -> DotNetMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DotNetMetricsSnapshotModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.getdotnet()


        asyncio.run(main())
        """
        _response = await self._raw_client.getdotnet(request_options=request_options)
        return _response.data

    async def getaspnet(self, *, request_options: typing.Optional[RequestOptions] = None) -> AspNetMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AspNetMetricsSnapshotModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.getaspnet()


        asyncio.run(main())
        """
        _response = await self._raw_client.getaspnet(request_options=request_options)
        return _response.data

    async def getaspnetroutes(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AspNetRouteMetricsSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AspNetRouteMetricsSnapshotModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.getaspnetroutes()


        asyncio.run(main())
        """
        _response = await self._raw_client.getaspnetroutes(request_options=request_options)
        return _response.data

    async def getoverview(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MetricsOverviewSnapshotModel:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsOverviewSnapshotModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.bdk_metrics.getoverview()


        asyncio.run(main())
        """
        _response = await self._raw_client.getoverview(request_options=request_options)
        return _response.data
