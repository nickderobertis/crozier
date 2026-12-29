

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.port_allocation_response import PortAllocationResponse
from ..types.port_config_response import PortConfigResponse
from ..types.port_release_response import PortReleaseResponse
from ..types.port_statistics import PortStatistics
from ..types.port_use_response import PortUseResponse
from ..types.ports_released_response import PortsReleasedResponse
from .raw_client import AsyncRawPortsClient, RawPortsClient


OMIT = typing.cast(typing.Any, ...)


class PortsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPortsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPortsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPortsClient
        """
        return self._raw_client

    def get_port_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortConfigResponse:
        """
        Returns the current port allocation service configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortConfigResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.get_port_config()
        """
        _response = self._raw_client.get_port_config(request_options=request_options)
        return _response.data

    def allocate_port(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortAllocationResponse:
        """
        Allocates a random available port in the configured range.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortAllocationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.allocate_port()
        """
        _response = self._raw_client.allocate_port(request_options=request_options)
        return _response.data

    def use_port(
        self,
        *,
        allocation_id: str,
        cluster_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortUseResponse:
        """
        Assigns a previously allocated port to a specific cluster and node.

        Parameters
        ----------
        allocation_id : str

        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortUseResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.use_port(
            allocation_id="allocation_id",
            cluster_id="cluster_id",
            node_id="node_id",
        )
        """
        _response = self._raw_client.use_port(
            allocation_id=allocation_id, cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data

    def get_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortAllocationResponse:
        """
        Returns details about a specific port allocation.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortAllocationResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.get_port_allocation(
            allocation_id="allocation_id",
        )
        """
        _response = self._raw_client.get_port_allocation(allocation_id, request_options=request_options)
        return _response.data

    def cancel_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortReleaseResponse:
        """
        Releases a port back to the available pool.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortReleaseResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.cancel_port_allocation(
            allocation_id="allocation_id",
        )
        """
        _response = self._raw_client.cancel_port_allocation(allocation_id, request_options=request_options)
        return _response.data

    def list_port_allocations(
        self,
        *,
        status: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PortAllocationResponse]:
        """
        Lists all port allocations with optional filtering.

        Parameters
        ----------
        status : typing.Optional[str]
            Filter by status (allocated or in_use)

        cluster_id : typing.Optional[str]
            Filter by cluster ID

        node_id : typing.Optional[str]
            Filter by node ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PortAllocationResponse]
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.list_port_allocations()
        """
        _response = self._raw_client.list_port_allocations(
            status=status, cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data

    def get_port_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortStatistics:
        """
        Provides statistics about port allocation usage.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortStatistics
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.get_port_statistics()
        """
        _response = self._raw_client.get_port_statistics(request_options=request_options)
        return _response.data

    def release_ports_by_cluster_node(
        self,
        *,
        cluster_id: str,
        node_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortsReleasedResponse:
        """
        Releases all ports associated with a cluster or node.

        Parameters
        ----------
        cluster_id : str

        node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortsReleasedResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            base_url="https://yourhost.com/path/to/api",
        )
        client.ports.release_ports_by_cluster_node(
            cluster_id="cluster_id",
        )
        """
        _response = self._raw_client.release_ports_by_cluster_node(
            cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data


class AsyncPortsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPortsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPortsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPortsClient
        """
        return self._raw_client

    async def get_port_config(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortConfigResponse:
        """
        Returns the current port allocation service configuration.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortConfigResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.get_port_config()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_port_config(request_options=request_options)
        return _response.data

    async def allocate_port(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortAllocationResponse:
        """
        Allocates a random available port in the configured range.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortAllocationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.allocate_port()


        asyncio.run(main())
        """
        _response = await self._raw_client.allocate_port(request_options=request_options)
        return _response.data

    async def use_port(
        self,
        *,
        allocation_id: str,
        cluster_id: str,
        node_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortUseResponse:
        """
        Assigns a previously allocated port to a specific cluster and node.

        Parameters
        ----------
        allocation_id : str

        cluster_id : str

        node_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortUseResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.use_port(
                allocation_id="allocation_id",
                cluster_id="cluster_id",
                node_id="node_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.use_port(
            allocation_id=allocation_id, cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data

    async def get_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortAllocationResponse:
        """
        Returns details about a specific port allocation.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortAllocationResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.get_port_allocation(
                allocation_id="allocation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_port_allocation(allocation_id, request_options=request_options)
        return _response.data

    async def cancel_port_allocation(
        self, allocation_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PortReleaseResponse:
        """
        Releases a port back to the available pool.

        Parameters
        ----------
        allocation_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortReleaseResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.cancel_port_allocation(
                allocation_id="allocation_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_port_allocation(allocation_id, request_options=request_options)
        return _response.data

    async def list_port_allocations(
        self,
        *,
        status: typing.Optional[str] = None,
        cluster_id: typing.Optional[str] = None,
        node_id: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[PortAllocationResponse]:
        """
        Lists all port allocations with optional filtering.

        Parameters
        ----------
        status : typing.Optional[str]
            Filter by status (allocated or in_use)

        cluster_id : typing.Optional[str]
            Filter by cluster ID

        node_id : typing.Optional[str]
            Filter by node ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PortAllocationResponse]
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.list_port_allocations()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_port_allocations(
            status=status, cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data

    async def get_port_statistics(self, *, request_options: typing.Optional[RequestOptions] = None) -> PortStatistics:
        """
        Provides statistics about port allocation usage.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortStatistics
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.get_port_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_port_statistics(request_options=request_options)
        return _response.data

    async def release_ports_by_cluster_node(
        self,
        *,
        cluster_id: str,
        node_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PortsReleasedResponse:
        """
        Releases all ports associated with a cluster or node.

        Parameters
        ----------
        cluster_id : str

        node_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PortsReleasedResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.ports.release_ports_by_cluster_node(
                cluster_id="cluster_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.release_ports_by_cluster_node(
            cluster_id=cluster_id, node_id=node_id, request_options=request_options
        )
        return _response.data
