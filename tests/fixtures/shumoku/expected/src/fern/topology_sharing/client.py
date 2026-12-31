

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.share_topology_result import ShareTopologyResult
from ..types.unshare_topology_result import UnshareTopologyResult
from .raw_client import AsyncRawTopologySharingClient, RawTopologySharingClient


class TopologySharingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologySharingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologySharingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologySharingClient
        """
        return self._raw_client

    def post_topologies_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ShareTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareTopologyResult
            Share token

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sharing.post_topologies_by_id_share(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_share(id, request_options=request_options)
        return _response.data

    def delete_topologies_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnshareTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnshareTopologyResult
            Sharing disabled

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sharing.delete_topologies_by_id_share(
            id="id",
        )
        """
        _response = self._raw_client.delete_topologies_by_id_share(id, request_options=request_options)
        return _response.data


class AsyncTopologySharingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologySharingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologySharingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologySharingClient
        """
        return self._raw_client

    async def post_topologies_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ShareTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ShareTopologyResult
            Share token

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sharing.post_topologies_by_id_share(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_share(id, request_options=request_options)
        return _response.data

    async def delete_topologies_by_id_share(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UnshareTopologyResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnshareTopologyResult
            Sharing disabled

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sharing.delete_topologies_by_id_share(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id_share(id, request_options=request_options)
        return _response.data
