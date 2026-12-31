

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.add_topology_source import AddTopologySource
from ..types.sync_topology_source_result import SyncTopologySourceResult
from ..types.topology_data_source import TopologyDataSource
from ..types.topology_source_success import TopologySourceSuccess
from .raw_client import AsyncRawTopologySourcesClient, RawTopologySourcesClient
from .types.post_topologies_by_topology_id_sources_by_source_id_clear_response import (
    PostTopologiesByTopologyIdSourcesBySourceIdClearResponse,
)
from .types.post_topologies_by_topology_id_sources_by_source_id_probe_response import (
    PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse,
)
from .types.post_topologies_by_topology_id_sources_response import PostTopologiesByTopologyIdSourcesResponse
from .types.put_topologies_by_topology_id_sources_request_sources_item import (
    PutTopologiesByTopologyIdSourcesRequestSourcesItem,
)
from .types.update_topology_source_link_contribution import UpdateTopologySourceLinkContribution
from .types.update_topology_source_node_contribution import UpdateTopologySourceNodeContribution
from .types.update_topology_source_sync_mode import UpdateTopologySourceSyncMode


OMIT = typing.cast(typing.Any, ...)


class TopologySourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologySourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologySourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologySourcesClient
        """
        return self._raw_client

    def get_topologies_by_topology_id_sources(
        self, topology_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TopologyDataSource]:
        """
        Parameters
        ----------
        topology_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TopologyDataSource]
            Attached sources

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.get_topologies_by_topology_id_sources(
            topology_id="topologyId",
        )
        """
        _response = self._raw_client.get_topologies_by_topology_id_sources(topology_id, request_options=request_options)
        return _response.data

    def post_topologies_by_topology_id_sources(
        self, topology_id: str, *, request: AddTopologySource, request_options: typing.Optional[RequestOptions] = None
    ) -> PostTopologiesByTopologyIdSourcesResponse:
        """
        Parameters
        ----------
        topology_id : str

        request : AddTopologySource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesResponse
            Attached source

        Examples
        --------
        from fern import (
            AddTopologySourceDataSourceId,
            AddTopologySourceDataSourceIdPurpose,
            FernApi,
        )

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.post_topologies_by_topology_id_sources(
            topology_id="topologyId",
            request=AddTopologySourceDataSourceId(
                data_source_id="dataSourceId",
                purpose=AddTopologySourceDataSourceIdPurpose.TOPOLOGY,
            ),
        )
        """
        _response = self._raw_client.post_topologies_by_topology_id_sources(
            topology_id, request=request, request_options=request_options
        )
        return _response.data

    def put_topologies_by_topology_id_sources(
        self,
        topology_id: str,
        *,
        sources: typing.Sequence[PutTopologiesByTopologyIdSourcesRequestSourcesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TopologyDataSource]:
        """
        Parameters
        ----------
        topology_id : str

        sources : typing.Sequence[PutTopologiesByTopologyIdSourcesRequestSourcesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TopologyDataSource]
            Attached sources

        Examples
        --------
        from fern.topology_sources import (
            PutTopologiesByTopologyIdSourcesRequestSourcesItem,
            PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose,
        )

        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.put_topologies_by_topology_id_sources(
            topology_id="topologyId",
            sources=[
                PutTopologiesByTopologyIdSourcesRequestSourcesItem(
                    data_source_id="dataSourceId",
                    purpose=PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose.TOPOLOGY,
                )
            ],
        )
        """
        _response = self._raw_client.put_topologies_by_topology_id_sources(
            topology_id, sources=sources, request_options=request_options
        )
        return _response.data

    def put_topologies_by_topology_id_sources_by_source_id(
        self,
        topology_id: str,
        source_id: str,
        *,
        sync_mode: typing.Optional[UpdateTopologySourceSyncMode] = OMIT,
        priority: typing.Optional[int] = OMIT,
        options_json: typing.Optional[str] = OMIT,
        node_contribution: typing.Optional[UpdateTopologySourceNodeContribution] = OMIT,
        link_contribution: typing.Optional[UpdateTopologySourceLinkContribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopologyDataSource:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        sync_mode : typing.Optional[UpdateTopologySourceSyncMode]

        priority : typing.Optional[int]

        options_json : typing.Optional[str]

        node_contribution : typing.Optional[UpdateTopologySourceNodeContribution]

        link_contribution : typing.Optional[UpdateTopologySourceLinkContribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyDataSource
            Updated source

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.put_topologies_by_topology_id_sources_by_source_id(
            topology_id="topologyId",
            source_id="sourceId",
        )
        """
        _response = self._raw_client.put_topologies_by_topology_id_sources_by_source_id(
            topology_id,
            source_id,
            sync_mode=sync_mode,
            priority=priority,
            options_json=options_json,
            node_contribution=node_contribution,
            link_contribution=link_contribution,
            request_options=request_options,
        )
        return _response.data

    def delete_topologies_by_topology_id_sources_by_source_id(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySourceSuccess:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySourceSuccess
            Source detached

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.delete_topologies_by_topology_id_sources_by_source_id(
            topology_id="topologyId",
            source_id="sourceId",
        )
        """
        _response = self._raw_client.delete_topologies_by_topology_id_sources_by_source_id(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    def post_topologies_by_topology_id_sources_by_source_id_clear(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdClearResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdClearResponse
            Contribution cleared

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_clear(
            topology_id="topologyId",
            source_id="sourceId",
        )
        """
        _response = self._raw_client.post_topologies_by_topology_id_sources_by_source_id_clear(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    def post_topologies_by_topology_id_sources_by_source_id_probe(
        self,
        topology_id: str,
        source_id: str,
        *,
        seeds: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        seeds : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse
            Probe observation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_probe(
            topology_id="topologyId",
            source_id="sourceId",
            seeds=["seeds"],
        )
        """
        _response = self._raw_client.post_topologies_by_topology_id_sources_by_source_id_probe(
            topology_id, source_id, seeds=seeds, request_options=request_options
        )
        return _response.data

    def post_topologies_by_topology_id_sources_by_source_id_sync(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncTopologySourceResult:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncTopologySourceResult
            Source snapshot and observation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_sync(
            topology_id="topologyId",
            source_id="sourceId",
        )
        """
        _response = self._raw_client.post_topologies_by_topology_id_sources_by_source_id_sync(
            topology_id, source_id, request_options=request_options
        )
        return _response.data


class AsyncTopologySourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologySourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologySourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologySourcesClient
        """
        return self._raw_client

    async def get_topologies_by_topology_id_sources(
        self, topology_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[TopologyDataSource]:
        """
        Parameters
        ----------
        topology_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TopologyDataSource]
            Attached sources

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.get_topologies_by_topology_id_sources(
                topology_id="topologyId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_topology_id_sources(
            topology_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_topology_id_sources(
        self, topology_id: str, *, request: AddTopologySource, request_options: typing.Optional[RequestOptions] = None
    ) -> PostTopologiesByTopologyIdSourcesResponse:
        """
        Parameters
        ----------
        topology_id : str

        request : AddTopologySource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesResponse
            Attached source

        Examples
        --------
        import asyncio

        from fern import (
            AddTopologySourceDataSourceId,
            AddTopologySourceDataSourceIdPurpose,
            AsyncFernApi,
        )

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.post_topologies_by_topology_id_sources(
                topology_id="topologyId",
                request=AddTopologySourceDataSourceId(
                    data_source_id="dataSourceId",
                    purpose=AddTopologySourceDataSourceIdPurpose.TOPOLOGY,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_topology_id_sources(
            topology_id, request=request, request_options=request_options
        )
        return _response.data

    async def put_topologies_by_topology_id_sources(
        self,
        topology_id: str,
        *,
        sources: typing.Sequence[PutTopologiesByTopologyIdSourcesRequestSourcesItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[TopologyDataSource]:
        """
        Parameters
        ----------
        topology_id : str

        sources : typing.Sequence[PutTopologiesByTopologyIdSourcesRequestSourcesItem]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[TopologyDataSource]
            Attached sources

        Examples
        --------
        import asyncio

        from fern.topology_sources import (
            PutTopologiesByTopologyIdSourcesRequestSourcesItem,
            PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose,
        )

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.put_topologies_by_topology_id_sources(
                topology_id="topologyId",
                sources=[
                    PutTopologiesByTopologyIdSourcesRequestSourcesItem(
                        data_source_id="dataSourceId",
                        purpose=PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose.TOPOLOGY,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_topology_id_sources(
            topology_id, sources=sources, request_options=request_options
        )
        return _response.data

    async def put_topologies_by_topology_id_sources_by_source_id(
        self,
        topology_id: str,
        source_id: str,
        *,
        sync_mode: typing.Optional[UpdateTopologySourceSyncMode] = OMIT,
        priority: typing.Optional[int] = OMIT,
        options_json: typing.Optional[str] = OMIT,
        node_contribution: typing.Optional[UpdateTopologySourceNodeContribution] = OMIT,
        link_contribution: typing.Optional[UpdateTopologySourceLinkContribution] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> TopologyDataSource:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        sync_mode : typing.Optional[UpdateTopologySourceSyncMode]

        priority : typing.Optional[int]

        options_json : typing.Optional[str]

        node_contribution : typing.Optional[UpdateTopologySourceNodeContribution]

        link_contribution : typing.Optional[UpdateTopologySourceLinkContribution]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyDataSource
            Updated source

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.put_topologies_by_topology_id_sources_by_source_id(
                topology_id="topologyId",
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_topology_id_sources_by_source_id(
            topology_id,
            source_id,
            sync_mode=sync_mode,
            priority=priority,
            options_json=options_json,
            node_contribution=node_contribution,
            link_contribution=link_contribution,
            request_options=request_options,
        )
        return _response.data

    async def delete_topologies_by_topology_id_sources_by_source_id(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologySourceSuccess:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologySourceSuccess
            Source detached

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.delete_topologies_by_topology_id_sources_by_source_id(
                topology_id="topologyId",
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_topology_id_sources_by_source_id(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_topology_id_sources_by_source_id_clear(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdClearResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdClearResponse
            Contribution cleared

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_clear(
                topology_id="topologyId",
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_topology_id_sources_by_source_id_clear(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_topology_id_sources_by_source_id_probe(
        self,
        topology_id: str,
        source_id: str,
        *,
        seeds: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        seeds : typing.Sequence[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse
            Probe observation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_probe(
                topology_id="topologyId",
                source_id="sourceId",
                seeds=["seeds"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_topology_id_sources_by_source_id_probe(
            topology_id, source_id, seeds=seeds, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_topology_id_sources_by_source_id_sync(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> SyncTopologySourceResult:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SyncTopologySourceResult
            Source snapshot and observation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_sources.post_topologies_by_topology_id_sources_by_source_id_sync(
                topology_id="topologyId",
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_topology_id_sources_by_source_id_sync(
            topology_id, source_id, request_options=request_options
        )
        return _response.data
