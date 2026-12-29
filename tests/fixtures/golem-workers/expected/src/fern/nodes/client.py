

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.create_node_response import CreateNodeResponse
from ..types.delete_node_response import DeleteNodeResponse
from ..types.get_node_response import GetNodeResponse
from ..types.node_config import NodeConfig
from ..types.node_network_config import NodeNetworkConfig
from .raw_client import AsyncRawNodesClient, RawNodesClient


OMIT = typing.cast(typing.Any, ...)


class NodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawNodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawNodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawNodesClient
        """
        return self._raw_client

    def create_node(
        self,
        cluster_id_path_param: str,
        *,
        cluster_id: typing.Optional[str] = OMIT,
        budget_type: typing.Optional[str] = OMIT,
        node_networks: typing.Optional[typing.Dict[str, NodeNetworkConfig]] = OMIT,
        node_type: typing.Optional[str] = OMIT,
        node_config: typing.Optional[NodeConfig] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateNodeResponse:
        """
        Creates node. Apply logic from cluster configuration.

        Parameters
        ----------
        cluster_id_path_param : str
            Cluster to which the new node will be attached

        cluster_id : typing.Optional[str]

        budget_type : typing.Optional[str]

        node_networks : typing.Optional[typing.Dict[str, NodeNetworkConfig]]


        node_type : typing.Optional[str]

        node_config : typing.Optional[NodeConfig]

        labels : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateNodeResponse
            Successful Response

        Examples
        --------
        from fern import (
            FernApi,
            MarketConfig,
            MarketConfigDemand,
            NodeConfig,
            NodeNetworkConfig,
        )

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.nodes.create_node(
            cluster_id_path_param="example",
            cluster_id="example",
            node_networks={"default": NodeNetworkConfig()},
            node_config=NodeConfig(
                market_config=MarketConfig(
                    demand=MarketConfigDemand(
                        payloads=[
                            {
                                "golem_workers.payloads.ClusterNodePayload": {
                                    "image_tag": "modelserve/echo-test:2"
                                }
                            }
                        ],
                    ),
                ),
            ),
        )
        """
        _response = self._raw_client.create_node(
            cluster_id_path_param,
            cluster_id=cluster_id,
            budget_type=budget_type,
            node_networks=node_networks,
            node_type=node_type,
            node_config=node_config,
            labels=labels,
            request_options=request_options,
        )
        return _response.data

    def get_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNodeResponse:
        """
        Get details for a specific node.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNodeResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.nodes.get_node(
            cluster_id="cluster_id",
            node_id="node_id",
        )
        """
        _response = self._raw_client.get_node(cluster_id, node_id, request_options=request_options)
        return _response.data

    def delete_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNodeResponse:
        """
        Delete a node from a cluster.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNodeResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.nodes.delete_node(
            cluster_id="cluster_id",
            node_id="node_id",
        )
        """
        _response = self._raw_client.delete_node(cluster_id, node_id, request_options=request_options)
        return _response.data


class AsyncNodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawNodesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawNodesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawNodesClient
        """
        return self._raw_client

    async def create_node(
        self,
        cluster_id_path_param: str,
        *,
        cluster_id: typing.Optional[str] = OMIT,
        budget_type: typing.Optional[str] = OMIT,
        node_networks: typing.Optional[typing.Dict[str, NodeNetworkConfig]] = OMIT,
        node_type: typing.Optional[str] = OMIT,
        node_config: typing.Optional[NodeConfig] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateNodeResponse:
        """
        Creates node. Apply logic from cluster configuration.

        Parameters
        ----------
        cluster_id_path_param : str
            Cluster to which the new node will be attached

        cluster_id : typing.Optional[str]

        budget_type : typing.Optional[str]

        node_networks : typing.Optional[typing.Dict[str, NodeNetworkConfig]]


        node_type : typing.Optional[str]

        node_config : typing.Optional[NodeConfig]

        labels : typing.Optional[typing.Dict[str, typing.Any]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateNodeResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import (
            AsyncFernApi,
            MarketConfig,
            MarketConfigDemand,
            NodeConfig,
            NodeNetworkConfig,
        )

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.nodes.create_node(
                cluster_id_path_param="example",
                cluster_id="example",
                node_networks={"default": NodeNetworkConfig()},
                node_config=NodeConfig(
                    market_config=MarketConfig(
                        demand=MarketConfigDemand(
                            payloads=[
                                {
                                    "golem_workers.payloads.ClusterNodePayload": {
                                        "image_tag": "modelserve/echo-test:2"
                                    }
                                }
                            ],
                        ),
                    ),
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_node(
            cluster_id_path_param,
            cluster_id=cluster_id,
            budget_type=budget_type,
            node_networks=node_networks,
            node_type=node_type,
            node_config=node_config,
            labels=labels,
            request_options=request_options,
        )
        return _response.data

    async def get_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetNodeResponse:
        """
        Get details for a specific node.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetNodeResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.nodes.get_node(
                cluster_id="cluster_id",
                node_id="node_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_node(cluster_id, node_id, request_options=request_options)
        return _response.data

    async def delete_node(
        self, cluster_id: str, node_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteNodeResponse:
        """
        Delete a node from a cluster.

        Parameters
        ----------
        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteNodeResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.nodes.delete_node(
                cluster_id="cluster_id",
                node_id="node_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_node(cluster_id, node_id, request_options=request_options)
        return _response.data
