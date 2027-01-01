

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.public_alert import PublicAlert
from ..types.public_dashboard import PublicDashboard
from ..types.public_topology_metadata import PublicTopologyMetadata
from ..types.topology_context import TopologyContext
from ..types.topology_graph import TopologyGraph
from ..types.topology_render import TopologyRender
from ..types.topology_view import TopologyView
from .raw_client import AsyncRawPublicSharesClient, RawPublicSharesClient
from .types.get_share_dashboards_by_token_datasources_by_id_alerts_request_min_severity import (
    GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity,
)


class PublicSharesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPublicSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPublicSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPublicSharesClient
        """
        return self._raw_client

    def get_share_topologies_by_token(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Shared topology context

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_topologies_by_token(
            token="token",
        )
        """
        _response = self._raw_client.get_share_topologies_by_token(token, request_options=request_options)
        return _response.data

    def get_share_topologies_by_token_graph(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Shared topology graph

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_topologies_by_token_graph(
            token="token",
        )
        """
        _response = self._raw_client.get_share_topologies_by_token_graph(token, request_options=request_options)
        return _response.data

    def get_share_topologies_by_token_view(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyView:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyView
            Shared topology view

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_topologies_by_token_view(
            token="token",
        )
        """
        _response = self._raw_client.get_share_topologies_by_token_view(token, request_options=request_options)
        return _response.data

    def get_share_topologies_by_token_render(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyRender:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyRender
            Shared topology render

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_topologies_by_token_render(
            token="token",
        )
        """
        _response = self._raw_client.get_share_topologies_by_token_render(token, request_options=request_options)
        return _response.data

    def get_share_topologies_by_token_metrics_stream(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Metrics event stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        response = client.public_shares.get_share_topologies_by_token_metrics_stream(
            token="token",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_share_topologies_by_token_metrics_stream(token, request_options=request_options) as r:
            yield from r.data

    def get_share_dashboards_by_token(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicDashboard:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicDashboard
            Shared dashboard

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_dashboards_by_token(
            token="token",
        )
        """
        _response = self._raw_client.get_share_dashboards_by_token(token, request_options=request_options)
        return _response.data

    def get_share_dashboards_by_token_topologies_by_id(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicTopologyMetadata:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicTopologyMetadata
            Topology metadata

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_dashboards_by_token_topologies_by_id(
            token="token",
            id="id",
        )
        """
        _response = self._raw_client.get_share_dashboards_by_token_topologies_by_id(
            token, id, request_options=request_options
        )
        return _response.data

    def get_share_dashboards_by_token_topologies_by_id_graph(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Topology graph

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_dashboards_by_token_topologies_by_id_graph(
            token="token",
            id="id",
        )
        """
        _response = self._raw_client.get_share_dashboards_by_token_topologies_by_id_graph(
            token, id, request_options=request_options
        )
        return _response.data

    def get_share_dashboards_by_token_topologies_by_id_context(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Topology context

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_dashboards_by_token_topologies_by_id_context(
            token="token",
            id="id",
        )
        """
        _response = self._raw_client.get_share_dashboards_by_token_topologies_by_id_context(
            token, id, request_options=request_options
        )
        return _response.data

    def get_share_dashboards_by_token_topologies_by_id_metrics_stream(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[str]:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.Iterator[str]
            Metrics event stream

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        response = client.public_shares.get_share_dashboards_by_token_topologies_by_id_metrics_stream(
            token="token",
            id="id",
        )
        for chunk in response:
            yield chunk
        """
        with self._raw_client.get_share_dashboards_by_token_topologies_by_id_metrics_stream(
            token, id, request_options=request_options
        ) as r:
            yield from r.data

    def get_share_dashboards_by_token_datasources_by_id_alerts(
        self,
        token: str,
        id: str,
        *,
        time_range: typing.Optional[int] = None,
        active_only: typing.Optional[str] = None,
        min_severity: typing.Optional[GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PublicAlert]:
        """
        Parameters
        ----------
        token : str

        id : str

        time_range : typing.Optional[int]

        active_only : typing.Optional[str]

        min_severity : typing.Optional[GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicAlert]
            Projected alerts

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.public_shares.get_share_dashboards_by_token_datasources_by_id_alerts(
            token="token",
            id="id",
        )
        """
        _response = self._raw_client.get_share_dashboards_by_token_datasources_by_id_alerts(
            token,
            id,
            time_range=time_range,
            active_only=active_only,
            min_severity=min_severity,
            request_options=request_options,
        )
        return _response.data


class AsyncPublicSharesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPublicSharesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPublicSharesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPublicSharesClient
        """
        return self._raw_client

    async def get_share_topologies_by_token(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Shared topology context

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_topologies_by_token(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_topologies_by_token(token, request_options=request_options)
        return _response.data

    async def get_share_topologies_by_token_graph(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Shared topology graph

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_topologies_by_token_graph(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_topologies_by_token_graph(token, request_options=request_options)
        return _response.data

    async def get_share_topologies_by_token_view(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyView:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyView
            Shared topology view

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_topologies_by_token_view(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_topologies_by_token_view(token, request_options=request_options)
        return _response.data

    async def get_share_topologies_by_token_render(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyRender:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyRender
            Shared topology render

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_topologies_by_token_render(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_topologies_by_token_render(token, request_options=request_options)
        return _response.data

    async def get_share_topologies_by_token_metrics_stream(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Metrics event stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = (
                client.public_shares.get_share_topologies_by_token_metrics_stream(
                    token="token",
                )
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_share_topologies_by_token_metrics_stream(
            token, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_share_dashboards_by_token(
        self, token: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicDashboard:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicDashboard
            Shared dashboard

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_dashboards_by_token(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_dashboards_by_token(token, request_options=request_options)
        return _response.data

    async def get_share_dashboards_by_token_topologies_by_id(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PublicTopologyMetadata:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PublicTopologyMetadata
            Topology metadata

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_dashboards_by_token_topologies_by_id(
                token="token",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_dashboards_by_token_topologies_by_id(
            token, id, request_options=request_options
        )
        return _response.data

    async def get_share_dashboards_by_token_topologies_by_id_graph(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyGraph:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyGraph
            Topology graph

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_dashboards_by_token_topologies_by_id_graph(
                token="token",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_dashboards_by_token_topologies_by_id_graph(
            token, id, request_options=request_options
        )
        return _response.data

    async def get_share_dashboards_by_token_topologies_by_id_context(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyContext:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyContext
            Topology context

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_dashboards_by_token_topologies_by_id_context(
                token="token",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_dashboards_by_token_topologies_by_id_context(
            token, id, request_options=request_options
        )
        return _response.data

    async def get_share_dashboards_by_token_topologies_by_id_metrics_stream(
        self, token: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[str]:
        """
        Parameters
        ----------
        token : str

        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Yields
        ------
        typing.AsyncIterator[str]
            Metrics event stream

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            response = client.public_shares.get_share_dashboards_by_token_topologies_by_id_metrics_stream(
                token="token",
                id="id",
            )
            async for chunk in response:
                yield chunk


        asyncio.run(main())
        """
        async with self._raw_client.get_share_dashboards_by_token_topologies_by_id_metrics_stream(
            token, id, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_share_dashboards_by_token_datasources_by_id_alerts(
        self,
        token: str,
        id: str,
        *,
        time_range: typing.Optional[int] = None,
        active_only: typing.Optional[str] = None,
        min_severity: typing.Optional[GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PublicAlert]:
        """
        Parameters
        ----------
        token : str

        id : str

        time_range : typing.Optional[int]

        active_only : typing.Optional[str]

        min_severity : typing.Optional[GetShareDashboardsByTokenDatasourcesByIdAlertsRequestMinSeverity]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PublicAlert]
            Projected alerts

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.public_shares.get_share_dashboards_by_token_datasources_by_id_alerts(
                token="token",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_share_dashboards_by_token_datasources_by_id_alerts(
            token,
            id,
            time_range=time_range,
            active_only=active_only,
            min_severity=min_severity,
            request_options=request_options,
        )
        return _response.data
