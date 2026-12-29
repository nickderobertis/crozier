

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.allocation_config import AllocationConfig
from ..types.budget_config import BudgetConfig
from ..types.create_cluster_response import CreateClusterResponse
from ..types.delete_cluster_response import DeleteClusterResponse
from ..types.get_cluster_response import GetClusterResponse
from ..types.network_config import NetworkConfig
from ..types.node_config import NodeConfig
from ..types.payment_config import PaymentConfig
from .raw_client import AsyncRawClustersClient, RawClustersClient


OMIT = typing.cast(typing.Any, ...)


class ClustersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawClustersClient
        """
        return self._raw_client

    def list_clusters(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Lists available clusters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.clusters.list_clusters()
        """
        _response = self._raw_client.list_clusters(request_options=request_options)
        return _response.data

    def create_cluster(
        self,
        *,
        budget_types: typing.Dict[str, BudgetConfig],
        cluster_id: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_config: typing.Optional[PaymentConfig] = OMIT,
        allocation_config: typing.Optional[AllocationConfig] = OMIT,
        network_types: typing.Optional[typing.Dict[str, NetworkConfig]] = OMIT,
        node_types: typing.Optional[typing.Dict[str, NodeConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterResponse:
        """
        Creates cluster and schedules its start.

        Parameters
        ----------
        budget_types : typing.Dict[str, BudgetConfig]
            Collection of Budget configurations that nodes can reference by the key.

        cluster_id : typing.Optional[str]

        labels : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata labels for the cluster in key-value format.

        payment_config : typing.Optional[PaymentConfig]
            Payment configuration that will be applied on the whole cluster. Can be replaced by `payment_config` in `budget_types`.

        allocation_config : typing.Optional[AllocationConfig]
            Allocation configuration that will be applied on the whole cluster. Can be replaced by `allocation_config` in `budget_types`.

        network_types : typing.Optional[typing.Dict[str, NetworkConfig]]
            Collection of Network configurations that nodes can reference by the key.

        node_types : typing.Optional[typing.Dict[str, NodeConfig]]
            Collection of Node configurations that nodes can reference by the key. Can be extended by the node.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterResponse
            Successful Response

        Examples
        --------
        from fern import BudgetConfig, BudgetScope, FernApi, NetworkConfig

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.clusters.create_cluster(
            cluster_id="example",
            budget_types={
                "default": BudgetConfig(
                    budget={
                        "golem_workers.budgets.AveragePerCpuUsageLinearModelBudget": {
                            "average_cpu_load": 1,
                            "average_duration_hours": 0.5,
                            "average_max_cost": 1.5,
                        }
                    },
                    scope=BudgetScope.CLUSTER,
                )
            },
            network_types={
                "default": NetworkConfig(
                    ip="192.168.0.0/16",
                )
            },
        )
        """
        _response = self._raw_client.create_cluster(
            budget_types=budget_types,
            cluster_id=cluster_id,
            labels=labels,
            payment_config=payment_config,
            allocation_config=allocation_config,
            network_types=network_types,
            node_types=node_types,
            request_options=request_options,
        )
        return _response.data

    def get_cluster(
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClusterResponse:
        """
        Get details for a specific cluster.

        Parameters
        ----------
        cluster_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClusterResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.clusters.get_cluster(
            cluster_id="cluster_id",
        )
        """
        _response = self._raw_client.get_cluster(cluster_id, request_options=request_options)
        return _response.data

    def delete_cluster(
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClusterResponse:
        """
        Delete a cluster.

        Parameters
        ----------
        cluster_id : str
            cluster identifier given in create-cluster operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClusterResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.clusters.delete_cluster(
            cluster_id="example",
        )
        """
        _response = self._raw_client.delete_cluster(cluster_id, request_options=request_options)
        return _response.data


class AsyncClustersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawClustersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawClustersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawClustersClient
        """
        return self._raw_client

    async def list_clusters(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[str]:
        """
        Lists available clusters

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[str]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.clusters.list_clusters()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_clusters(request_options=request_options)
        return _response.data

    async def create_cluster(
        self,
        *,
        budget_types: typing.Dict[str, BudgetConfig],
        cluster_id: typing.Optional[str] = OMIT,
        labels: typing.Optional[typing.Dict[str, typing.Any]] = OMIT,
        payment_config: typing.Optional[PaymentConfig] = OMIT,
        allocation_config: typing.Optional[AllocationConfig] = OMIT,
        network_types: typing.Optional[typing.Dict[str, NetworkConfig]] = OMIT,
        node_types: typing.Optional[typing.Dict[str, NodeConfig]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateClusterResponse:
        """
        Creates cluster and schedules its start.

        Parameters
        ----------
        budget_types : typing.Dict[str, BudgetConfig]
            Collection of Budget configurations that nodes can reference by the key.

        cluster_id : typing.Optional[str]

        labels : typing.Optional[typing.Dict[str, typing.Any]]
            Metadata labels for the cluster in key-value format.

        payment_config : typing.Optional[PaymentConfig]
            Payment configuration that will be applied on the whole cluster. Can be replaced by `payment_config` in `budget_types`.

        allocation_config : typing.Optional[AllocationConfig]
            Allocation configuration that will be applied on the whole cluster. Can be replaced by `allocation_config` in `budget_types`.

        network_types : typing.Optional[typing.Dict[str, NetworkConfig]]
            Collection of Network configurations that nodes can reference by the key.

        node_types : typing.Optional[typing.Dict[str, NodeConfig]]
            Collection of Node configurations that nodes can reference by the key. Can be extended by the node.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateClusterResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, BudgetConfig, BudgetScope, NetworkConfig

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.clusters.create_cluster(
                cluster_id="example",
                budget_types={
                    "default": BudgetConfig(
                        budget={
                            "golem_workers.budgets.AveragePerCpuUsageLinearModelBudget": {
                                "average_cpu_load": 1,
                                "average_duration_hours": 0.5,
                                "average_max_cost": 1.5,
                            }
                        },
                        scope=BudgetScope.CLUSTER,
                    )
                },
                network_types={
                    "default": NetworkConfig(
                        ip="192.168.0.0/16",
                    )
                },
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cluster(
            budget_types=budget_types,
            cluster_id=cluster_id,
            labels=labels,
            payment_config=payment_config,
            allocation_config=allocation_config,
            network_types=network_types,
            node_types=node_types,
            request_options=request_options,
        )
        return _response.data

    async def get_cluster(
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetClusterResponse:
        """
        Get details for a specific cluster.

        Parameters
        ----------
        cluster_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetClusterResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.clusters.get_cluster(
                cluster_id="cluster_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster(cluster_id, request_options=request_options)
        return _response.data

    async def delete_cluster(
        self, cluster_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteClusterResponse:
        """
        Delete a cluster.

        Parameters
        ----------
        cluster_id : str
            cluster identifier given in create-cluster operation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteClusterResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.clusters.delete_cluster(
                cluster_id="example",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster(cluster_id, request_options=request_options)
        return _response.data
