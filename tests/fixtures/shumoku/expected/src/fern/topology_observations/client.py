

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.latest_topology_snapshot import LatestTopologySnapshot
from ..types.network_graph import NetworkGraph
from ..types.topology_observation import TopologyObservation
from .raw_client import AsyncRawTopologyObservationsClient, RawTopologyObservationsClient
from .types.get_topologies_by_id_observations_response_item import GetTopologiesByIdObservationsResponseItem
from .types.post_topologies_by_topology_id_sources_by_source_id_observation_request_status import (
    PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus,
)
from .types.post_topologies_by_topology_id_sources_by_source_id_observation_response import (
    PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
)


OMIT = typing.cast(typing.Any, ...)


class TopologyObservationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTopologyObservationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTopologyObservationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTopologyObservationsClient
        """
        return self._raw_client

    def get_topologies_by_id_observations(
        self, id: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetTopologiesByIdObservationsResponseItem]:
        """
        Parameters
        ----------
        id : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetTopologiesByIdObservationsResponseItem]
            Observation summaries

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_observations.get_topologies_by_id_observations(
            id="id",
        )
        """
        _response = self._raw_client.get_topologies_by_id_observations(id, limit=limit, request_options=request_options)
        return _response.data

    def get_topologies_by_id_observations_by_obs_id(
        self, id: str, obs_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyObservation:
        """
        Parameters
        ----------
        id : str

        obs_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyObservation
            Observation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_observations.get_topologies_by_id_observations_by_obs_id(
            id="id",
            obs_id="obsId",
        )
        """
        _response = self._raw_client.get_topologies_by_id_observations_by_obs_id(
            id, obs_id, request_options=request_options
        )
        return _response.data

    def get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LatestTopologySnapshot:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LatestTopologySnapshot
            Latest snapshot

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_observations.get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
            topology_id="topologyId",
            source_id="sourceId",
        )
        """
        _response = self._raw_client.get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    def post_topologies_by_topology_id_sources_by_source_id_observation(
        self,
        topology_id: str,
        source_id: str,
        *,
        graph: NetworkGraph,
        status: typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        graph : NetworkGraph

        status : typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse
            Recorded observation

        Examples
        --------
        from fern import FernApi, NetworkGraph

        client = FernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )
        client.topology_observations.post_topologies_by_topology_id_sources_by_source_id_observation(
            topology_id="topologyId",
            source_id="sourceId",
            graph=NetworkGraph(
                nodes=[{"key": "value"}],
                links=[{"key": "value"}],
            ),
        )
        """
        _response = self._raw_client.post_topologies_by_topology_id_sources_by_source_id_observation(
            topology_id, source_id, graph=graph, status=status, request_options=request_options
        )
        return _response.data


class AsyncTopologyObservationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTopologyObservationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTopologyObservationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTopologyObservationsClient
        """
        return self._raw_client

    async def get_topologies_by_id_observations(
        self, id: str, *, limit: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetTopologiesByIdObservationsResponseItem]:
        """
        Parameters
        ----------
        id : str

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetTopologiesByIdObservationsResponseItem]
            Observation summaries

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_observations.get_topologies_by_id_observations(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_observations(
            id, limit=limit, request_options=request_options
        )
        return _response.data

    async def get_topologies_by_id_observations_by_obs_id(
        self, id: str, obs_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TopologyObservation:
        """
        Parameters
        ----------
        id : str

        obs_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TopologyObservation
            Observation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_observations.get_topologies_by_id_observations_by_obs_id(
                id="id",
                obs_id="obsId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_id_observations_by_obs_id(
            id, obs_id, request_options=request_options
        )
        return _response.data

    async def get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
        self, topology_id: str, source_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> LatestTopologySnapshot:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LatestTopologySnapshot
            Latest snapshot

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_observations.get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
                topology_id="topologyId",
                source_id="sourceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_topologies_by_topology_id_sources_by_source_id_latest_snapshot(
            topology_id, source_id, request_options=request_options
        )
        return _response.data

    async def post_topologies_by_topology_id_sources_by_source_id_observation(
        self,
        topology_id: str,
        source_id: str,
        *,
        graph: NetworkGraph,
        status: typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse:
        """
        Parameters
        ----------
        topology_id : str

        source_id : str

        graph : NetworkGraph

        status : typing.Optional[PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse
            Recorded observation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, NetworkGraph

        client = AsyncFernApi(
            webhook_secret="YOUR_WEBHOOK_SECRET",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.topology_observations.post_topologies_by_topology_id_sources_by_source_id_observation(
                topology_id="topologyId",
                source_id="sourceId",
                graph=NetworkGraph(
                    nodes=[{"key": "value"}],
                    links=[{"key": "value"}],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_topologies_by_topology_id_sources_by_source_id_observation(
            topology_id, source_id, graph=graph, status=status, request_options=request_options
        )
        return _response.data
