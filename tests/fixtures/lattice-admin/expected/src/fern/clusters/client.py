

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.circuit_breaker_config import CircuitBreakerConfig
from ..types.cluster_config_load_balancer import ClusterConfigLoadBalancer
from ..types.cluster_config_type import ClusterConfigType
from ..types.cluster_info import ClusterInfo
from ..types.endpoint_config import EndpointConfig
from ..types.health_check_config import HealthCheckConfig
from .raw_client import AsyncRawClustersClient, RawClustersClient
from .types.list_cluster_endpoints_response import ListClusterEndpointsResponse
from .types.list_clusters_request_order import ListClustersRequestOrder
from .types.list_clusters_response import ListClustersResponse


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

    def list_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[ListClustersRequestOrder] = None,
        name: typing.Optional[str] = None,
        healthy: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClustersResponse:
        """
        Returns a paginated list of configured clusters

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        sort : typing.Optional[str]
            Field to sort by

        order : typing.Optional[ListClustersRequestOrder]
            Sort order

        name : typing.Optional[str]
            Filter by cluster name (prefix match)

        healthy : typing.Optional[bool]
            Filter by health status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClustersResponse
            List of clusters

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.list_clusters()
        """
        _response = self._raw_client.list_clusters(
            limit=limit,
            offset=offset,
            sort=sort,
            order=order,
            name=name,
            healthy=healthy,
            request_options=request_options,
        )
        return _response.data

    def create_cluster(
        self,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Creates a new upstream cluster.

        Parameters
        ----------
        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.create_cluster(
            name="name",
        )
        """
        _response = self._raw_client.create_cluster(
            name=name,
            type=type,
            load_balancer=load_balancer,
            connect_timeout=connect_timeout,
            endpoints=endpoints,
            health_check=health_check,
            circuit_breaker=circuit_breaker,
            request_options=request_options,
        )
        return _response.data

    def get_cluster(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Returns details of a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.get_cluster(
            name="name",
        )
        """
        _response = self._raw_client.get_cluster(name, request_options=request_options)
        return _response.data

    def update_cluster(
        self,
        name_: str,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Updates an existing cluster configuration.

        Parameters
        ----------
        name_ : str
            Cluster name

        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.update_cluster(
            name_="name",
            name="name",
        )
        """
        _response = self._raw_client.update_cluster(
            name_,
            name=name,
            type=type,
            load_balancer=load_balancer,
            connect_timeout=connect_timeout,
            endpoints=endpoints,
            health_check=health_check,
            circuit_breaker=circuit_breaker,
            request_options=request_options,
        )
        return _response.data

    def delete_cluster(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        *(Planned — not yet implemented.)*
        Removes a cluster from the configuration.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.delete_cluster(
            name="name",
        )
        """
        _response = self._raw_client.delete_cluster(name, request_options=request_options)
        return _response.data

    def list_cluster_endpoints(
        self,
        name: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClusterEndpointsResponse:
        """
        *(Planned — not yet implemented.)*
        Returns the endpoints for a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClusterEndpointsResponse
            List of endpoints

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.clusters.list_cluster_endpoints(
            name="name",
        )
        """
        _response = self._raw_client.list_cluster_endpoints(
            name, limit=limit, offset=offset, request_options=request_options
        )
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

    async def list_clusters(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[str] = None,
        order: typing.Optional[ListClustersRequestOrder] = None,
        name: typing.Optional[str] = None,
        healthy: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClustersResponse:
        """
        Returns a paginated list of configured clusters

        Parameters
        ----------
        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        sort : typing.Optional[str]
            Field to sort by

        order : typing.Optional[ListClustersRequestOrder]
            Sort order

        name : typing.Optional[str]
            Filter by cluster name (prefix match)

        healthy : typing.Optional[bool]
            Filter by health status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClustersResponse
            List of clusters

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.list_clusters()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_clusters(
            limit=limit,
            offset=offset,
            sort=sort,
            order=order,
            name=name,
            healthy=healthy,
            request_options=request_options,
        )
        return _response.data

    async def create_cluster(
        self,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Creates a new upstream cluster.

        Parameters
        ----------
        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.create_cluster(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_cluster(
            name=name,
            type=type,
            load_balancer=load_balancer,
            connect_timeout=connect_timeout,
            endpoints=endpoints,
            health_check=health_check,
            circuit_breaker=circuit_breaker,
            request_options=request_options,
        )
        return _response.data

    async def get_cluster(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Returns details of a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.get_cluster(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cluster(name, request_options=request_options)
        return _response.data

    async def update_cluster(
        self,
        name_: str,
        *,
        name: str,
        type: typing.Optional[ClusterConfigType] = OMIT,
        load_balancer: typing.Optional[ClusterConfigLoadBalancer] = OMIT,
        connect_timeout: typing.Optional[str] = OMIT,
        endpoints: typing.Optional[typing.Sequence[EndpointConfig]] = OMIT,
        health_check: typing.Optional[HealthCheckConfig] = OMIT,
        circuit_breaker: typing.Optional[CircuitBreakerConfig] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ClusterInfo:
        """
        *(Planned — not yet implemented.)*
        Updates an existing cluster configuration.

        Parameters
        ----------
        name_ : str
            Cluster name

        name : str
            Cluster name

        type : typing.Optional[ClusterConfigType]
            Cluster type

        load_balancer : typing.Optional[ClusterConfigLoadBalancer]
            Load balancing algorithm

        connect_timeout : typing.Optional[str]
            Connection timeout (e.g., "5s")

        endpoints : typing.Optional[typing.Sequence[EndpointConfig]]

        health_check : typing.Optional[HealthCheckConfig]

        circuit_breaker : typing.Optional[CircuitBreakerConfig]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ClusterInfo
            Cluster updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.update_cluster(
                name_="name",
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cluster(
            name_,
            name=name,
            type=type,
            load_balancer=load_balancer,
            connect_timeout=connect_timeout,
            endpoints=endpoints,
            health_check=health_check,
            circuit_breaker=circuit_breaker,
            request_options=request_options,
        )
        return _response.data

    async def delete_cluster(self, name: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        *(Planned — not yet implemented.)*
        Removes a cluster from the configuration.

        Parameters
        ----------
        name : str
            Cluster name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.delete_cluster(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cluster(name, request_options=request_options)
        return _response.data

    async def list_cluster_endpoints(
        self,
        name: str,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListClusterEndpointsResponse:
        """
        *(Planned — not yet implemented.)*
        Returns the endpoints for a specific cluster.

        Parameters
        ----------
        name : str
            Cluster name

        limit : typing.Optional[int]
            Maximum number of items to return

        offset : typing.Optional[int]
            Number of items to skip

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListClusterEndpointsResponse
            List of endpoints

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.clusters.list_cluster_endpoints(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_cluster_endpoints(
            name, limit=limit, offset=offset, request_options=request_options
        )
        return _response.data
