

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.started_topology_sync_job_result import StartedTopologySyncJobResult
from ..types.topology_sync_job_result import TopologySyncJobResult
from .raw_client import AsyncRawTopologySyncClient, RawTopologySyncClient


class TopologySyncClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologySyncClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologySyncClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologySyncClient
        """
        return self._raw_client

    def post_topologies_by_id_sync_from_source(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StartedTopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartedTopologySyncJobResult
            Sync job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sync.post_topologies_by_id_sync_from_source(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_sync_from_source(id, request_options=request_options)
        return _response.data

    def post_topologies_by_id_rebuild(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StartedTopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartedTopologySyncJobResult
            Sync job started

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sync.post_topologies_by_id_rebuild(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_rebuild(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_sync_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySyncJobResult
            Sync job state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sync.get_topologies_by_id_sync_job(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_sync_job(id, request_options=request_options)
        return _response.data

    def post_topologies_by_id_sync_job_cancel(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySyncJobResult
            Sync job state

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sync.post_topologies_by_id_sync_job_cancel(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_sync_job_cancel(id, request_options=request_options)
        return _response.data


class AsyncTopologySyncClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologySyncClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologySyncClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologySyncClient
        """
        return self._raw_client

    async def post_topologies_by_id_sync_from_source(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StartedTopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartedTopologySyncJobResult
            Sync job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sync.post_topologies_by_id_sync_from_source(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_sync_from_source(id, request_options=request_options)
        return _response.data

    async def post_topologies_by_id_rebuild(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> StartedTopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StartedTopologySyncJobResult
            Sync job started

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sync.post_topologies_by_id_rebuild(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_rebuild(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_sync_job(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySyncJobResult
            Sync job state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sync.get_topologies_by_id_sync_job(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_sync_job(id, request_options=request_options)
        return _response.data

    async def post_topologies_by_id_sync_job_cancel(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySyncJobResult:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySyncJobResult
            Sync job state

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sync.post_topologies_by_id_sync_job_cancel(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_sync_job_cancel(id, request_options=request_options)
        return _response.data
