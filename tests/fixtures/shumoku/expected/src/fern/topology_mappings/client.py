

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.mapping_success import MappingSuccess
from ..types.metrics_mapping import MetricsMapping
from .raw_client import AsyncRawTopologyMappingsClient, RawTopologyMappingsClient
from .types.delete_topologies_by_id_mapping_links_response import DeleteTopologiesByIdMappingLinksResponse
from .types.delete_topologies_by_id_mapping_nodes_response import DeleteTopologiesByIdMappingNodesResponse
from .types.get_topologies_by_id_mapping_orphans_response import GetTopologiesByIdMappingOrphansResponse
from .types.get_topologies_by_id_mapping_sources_response_item import GetTopologiesByIdMappingSourcesResponseItem
from .types.patch_topologies_by_id_mapping_links_by_link_id_response import (
    PatchTopologiesByIdMappingLinksByLinkIdResponse,
)
from .types.patch_topologies_by_id_mapping_nodes_by_node_id_response import (
    PatchTopologiesByIdMappingNodesByNodeIdResponse,
)
from .types.post_topologies_by_id_mapping_auto_map_links_response import PostTopologiesByIdMappingAutoMapLinksResponse
from .types.put_topologies_by_id_mapping_response import PutTopologiesByIdMappingResponse


OMIT = typing.cast(typing.Any, ...)


class TopologyMappingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologyMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologyMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologyMappingsClient
        """
        return self._raw_client

    def get_topologies_by_id_mapping(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsMapping:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsMapping
            Metrics mapping

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.get_topologies_by_id_mapping(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_mapping(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    def put_topologies_by_id_mapping(
        self,
        id: str,
        *,
        mapping: MetricsMapping,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutTopologiesByIdMappingResponse:
        """
        Parameters
        ----------
        id : str

        mapping : MetricsMapping

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutTopologiesByIdMappingResponse
            Updated mapping

        Examples
        --------
        from fern import (
            FernApi,
            MetricsMapping,
            MetricsMappingLinksValue,
            MetricsMappingNodesValue,
        )

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.put_topologies_by_id_mapping(
            id="id",
            mapping=MetricsMapping(
                nodes={"key": MetricsMappingNodesValue()},
                links={"key": MetricsMappingLinksValue()},
            ),
        )
        """
        _response = self._raw_client.put_topologies_by_id_mapping(
            id, mapping=mapping, source_id=source_id, request_options=request_options
        )
        return _response.data

    def get_topologies_by_id_mapping_sources(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetTopologiesByIdMappingSourcesResponseItem]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetTopologiesByIdMappingSourcesResponseItem]
            Source mappings

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.get_topologies_by_id_mapping_sources(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_mapping_sources(id, request_options=request_options)
        return _response.data

    def get_topologies_by_id_mapping_orphans(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetTopologiesByIdMappingOrphansResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTopologiesByIdMappingOrphansResponse
            Mapping orphans

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.get_topologies_by_id_mapping_orphans(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_mapping_orphans(id, request_options=request_options)
        return _response.data

    def post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
        self, id: str, entity_id: str, *, to_entity_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        entity_id : str

        to_entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Mapping reassigned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
            id="id",
            entity_id="entityId",
            to_entity_id="toEntityId",
        )
        """
        _response = self._raw_client.post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
            id, entity_id, to_entity_id=to_entity_id, request_options=request_options
        )
        return _response.data

    def delete_topologies_by_id_mapping_orphans_by_entity_id(
        self, id: str, entity_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Mapping discarded

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.delete_topologies_by_id_mapping_orphans_by_entity_id(
            id="id",
            entity_id="entityId",
        )
        """
        _response = self._raw_client.delete_topologies_by_id_mapping_orphans_by_entity_id(
            id, entity_id, request_options=request_options
        )
        return _response.data

    def post_topologies_by_id_registry_reset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Registry reset

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.post_topologies_by_id_registry_reset(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_registry_reset(id, request_options=request_options)
        return _response.data

    def patch_topologies_by_id_mapping_nodes_by_node_id(
        self,
        id: str,
        node_id: str,
        *,
        host_id: typing.Optional[str] = OMIT,
        host_name: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdMappingNodesByNodeIdResponse:
        """
        Parameters
        ----------
        id : str

        node_id : str

        host_id : typing.Optional[str]

        host_name : typing.Optional[str]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdMappingNodesByNodeIdResponse
            Updated node mapping

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.patch_topologies_by_id_mapping_nodes_by_node_id(
            id="id",
            node_id="nodeId",
        )
        """
        _response = self._raw_client.patch_topologies_by_id_mapping_nodes_by_node_id(
            id, node_id, host_id=host_id, host_name=host_name, source_id=source_id, request_options=request_options
        )
        return _response.data

    def patch_topologies_by_id_mapping_links_by_link_id(
        self,
        id: str,
        link_id: str,
        *,
        monitored_node_id: typing.Optional[str] = OMIT,
        interface: typing.Optional[str] = OMIT,
        bandwidth: typing.Optional[float] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdMappingLinksByLinkIdResponse:
        """
        Parameters
        ----------
        id : str

        link_id : str

        monitored_node_id : typing.Optional[str]

        interface : typing.Optional[str]

        bandwidth : typing.Optional[float]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdMappingLinksByLinkIdResponse
            Updated link mapping

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.patch_topologies_by_id_mapping_links_by_link_id(
            id="id",
            link_id="linkId",
        )
        """
        _response = self._raw_client.patch_topologies_by_id_mapping_links_by_link_id(
            id,
            link_id,
            monitored_node_id=monitored_node_id,
            interface=interface,
            bandwidth=bandwidth,
            source_id=source_id,
            request_options=request_options,
        )
        return _response.data

    def delete_topologies_by_id_mapping_nodes(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdMappingNodesResponse:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdMappingNodesResponse
            Deleted mapping count

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.delete_topologies_by_id_mapping_nodes(
            id="id",
        )
        """
        _response = self._raw_client.delete_topologies_by_id_mapping_nodes(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    def delete_topologies_by_id_mapping_links(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdMappingLinksResponse:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdMappingLinksResponse
            Deleted mapping count

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.delete_topologies_by_id_mapping_links(
            id="id",
        )
        """
        _response = self._raw_client.delete_topologies_by_id_mapping_links(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    def post_topologies_by_id_mapping_auto_map_links(
        self,
        id: str,
        *,
        overwrite: typing.Optional[bool] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByIdMappingAutoMapLinksResponse:
        """
        Parameters
        ----------
        id : str

        overwrite : typing.Optional[bool]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByIdMappingAutoMapLinksResponse
            Auto-map result

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_mappings.post_topologies_by_id_mapping_auto_map_links(
            id="id",
        )
        """
        _response = self._raw_client.post_topologies_by_id_mapping_auto_map_links(
            id, overwrite=overwrite, source_id=source_id, request_options=request_options
        )
        return _response.data


class AsyncTopologyMappingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologyMappingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologyMappingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologyMappingsClient
        """
        return self._raw_client

    async def get_topologies_by_id_mapping(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MetricsMapping:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MetricsMapping
            Metrics mapping

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.get_topologies_by_id_mapping(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_mapping(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    async def put_topologies_by_id_mapping(
        self,
        id: str,
        *,
        mapping: MetricsMapping,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutTopologiesByIdMappingResponse:
        """
        Parameters
        ----------
        id : str

        mapping : MetricsMapping

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PutTopologiesByIdMappingResponse
            Updated mapping

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            MetricsMapping,
            MetricsMappingLinksValue,
            MetricsMappingNodesValue,
        )

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.put_topologies_by_id_mapping(
                id="id",
                mapping=MetricsMapping(
                    nodes={"key": MetricsMappingNodesValue()},
                    links={"key": MetricsMappingLinksValue()},
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_topologies_by_id_mapping(
            id, mapping=mapping, source_id=source_id, request_options=request_options
        )
        return _response.data

    async def get_topologies_by_id_mapping_sources(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetTopologiesByIdMappingSourcesResponseItem]:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetTopologiesByIdMappingSourcesResponseItem]
            Source mappings

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.get_topologies_by_id_mapping_sources(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_mapping_sources(id, request_options=request_options)
        return _response.data

    async def get_topologies_by_id_mapping_orphans(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetTopologiesByIdMappingOrphansResponse:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetTopologiesByIdMappingOrphansResponse
            Mapping orphans

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.get_topologies_by_id_mapping_orphans(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_mapping_orphans(id, request_options=request_options)
        return _response.data

    async def post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
        self, id: str, entity_id: str, *, to_entity_id: str, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        entity_id : str

        to_entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Mapping reassigned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
                id="id",
                entity_id="entityId",
                to_entity_id="toEntityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_mapping_orphans_by_entity_id_reassign(
            id, entity_id, to_entity_id=to_entity_id, request_options=request_options
        )
        return _response.data

    async def delete_topologies_by_id_mapping_orphans_by_entity_id(
        self, id: str, entity_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        entity_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Mapping discarded

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.delete_topologies_by_id_mapping_orphans_by_entity_id(
                id="id",
                entity_id="entityId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id_mapping_orphans_by_entity_id(
            id, entity_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_id_registry_reset(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MappingSuccess:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MappingSuccess
            Registry reset

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.post_topologies_by_id_registry_reset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_registry_reset(id, request_options=request_options)
        return _response.data

    async def patch_topologies_by_id_mapping_nodes_by_node_id(
        self,
        id: str,
        node_id: str,
        *,
        host_id: typing.Optional[str] = OMIT,
        host_name: typing.Optional[str] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdMappingNodesByNodeIdResponse:
        """
        Parameters
        ----------
        id : str

        node_id : str

        host_id : typing.Optional[str]

        host_name : typing.Optional[str]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdMappingNodesByNodeIdResponse
            Updated node mapping

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.patch_topologies_by_id_mapping_nodes_by_node_id(
                id="id",
                node_id="nodeId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_topologies_by_id_mapping_nodes_by_node_id(
            id, node_id, host_id=host_id, host_name=host_name, source_id=source_id, request_options=request_options
        )
        return _response.data

    async def patch_topologies_by_id_mapping_links_by_link_id(
        self,
        id: str,
        link_id: str,
        *,
        monitored_node_id: typing.Optional[str] = OMIT,
        interface: typing.Optional[str] = OMIT,
        bandwidth: typing.Optional[float] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PatchTopologiesByIdMappingLinksByLinkIdResponse:
        """
        Parameters
        ----------
        id : str

        link_id : str

        monitored_node_id : typing.Optional[str]

        interface : typing.Optional[str]

        bandwidth : typing.Optional[float]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PatchTopologiesByIdMappingLinksByLinkIdResponse
            Updated link mapping

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.patch_topologies_by_id_mapping_links_by_link_id(
                id="id",
                link_id="linkId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_topologies_by_id_mapping_links_by_link_id(
            id,
            link_id,
            monitored_node_id=monitored_node_id,
            interface=interface,
            bandwidth=bandwidth,
            source_id=source_id,
            request_options=request_options,
        )
        return _response.data

    async def delete_topologies_by_id_mapping_nodes(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdMappingNodesResponse:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdMappingNodesResponse
            Deleted mapping count

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.delete_topologies_by_id_mapping_nodes(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id_mapping_nodes(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    async def delete_topologies_by_id_mapping_links(
        self,
        id: str,
        *,
        source_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> DeleteTopologiesByIdMappingLinksResponse:
        """
        Parameters
        ----------
        id : str

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteTopologiesByIdMappingLinksResponse
            Deleted mapping count

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.delete_topologies_by_id_mapping_links(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_topologies_by_id_mapping_links(
            id, source_id=source_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_id_mapping_auto_map_links(
        self,
        id: str,
        *,
        overwrite: typing.Optional[bool] = OMIT,
        source_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByIdMappingAutoMapLinksResponse:
        """
        Parameters
        ----------
        id : str

        overwrite : typing.Optional[bool]

        source_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByIdMappingAutoMapLinksResponse
            Auto-map result

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_mappings.post_topologies_by_id_mapping_auto_map_links(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_id_mapping_auto_map_links(
            id, overwrite=overwrite, source_id=source_id, request_options=request_options
        )
        return _response.data
