

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ip_route import IpRoute
from ..types.ip_routes import IpRoutes
from .raw_client import AsyncRawRoutingClient, RawRoutingClient


OMIT = typing.cast(typing.Any, ...)


class RoutingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRoutingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRoutingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRoutingClient
        """
        return self._raw_client

    def list_routes(self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None) -> IpRoutes:
        """
        Returns a list of all set routes

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IpRoutes
            Routing Table

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.list_routes(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.list_routes(interface_name, request_options=request_options)
        return _response.data

    def add_route(
        self,
        interface_name: str,
        *,
        destination: str,
        gateway: str,
        metric: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creating a new route

        Parameters
        ----------
        interface_name : str
            Name of interface

        destination : str
            Destination address or address space (CIDR Notation) for which this route is used. Default route is written as 0.0.0.0/0

        gateway : str
            Gateway which will be used to connect to the target network

        metric : typing.Optional[int]
            (optional) Metric indicates the associated cost of using the indicated route

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.add_route(
            interface_name="interfaceName",
            destination="192.168.0.0/24",
            gateway="192.168.0.1",
            metric=10,
        )
        """
        _response = self._raw_client.add_route(
            interface_name, destination=destination, gateway=gateway, metric=metric, request_options=request_options
        )
        return _response.data

    def update_routes(
        self, interface_name: str, *, request: IpRoutes, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the interface routes

        Parameters
        ----------
        interface_name : str
            Name of interface

        request : IpRoutes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi, IpRoute

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.update_routes(
            interface_name="interfaceName",
            request=[
                IpRoute(
                    destination="192.168.0.0/24",
                    gateway="192.168.0.1",
                    metric=10,
                )
            ],
        )
        """
        _response = self._raw_client.update_routes(interface_name, request=request, request_options=request_options)
        return _response.data

    def get_route(
        self, interface_name: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IpRoute:
        """
        Get a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IpRoute
            The specific route

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.get_route(
            interface_name="interfaceName",
            index=1,
        )
        """
        _response = self._raw_client.get_route(interface_name, index, request_options=request_options)
        return _response.data

    def update_route(
        self,
        interface_name: str,
        index: int,
        *,
        destination: str,
        gateway: str,
        metric: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

        destination : str
            Destination address or address space (CIDR Notation) for which this route is used. Default route is written as 0.0.0.0/0

        gateway : str
            Gateway which will be used to connect to the target network

        metric : typing.Optional[int]
            (optional) Metric indicates the associated cost of using the indicated route

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.update_route(
            interface_name="interfaceName",
            index=1,
            destination="192.168.0.0/24",
            gateway="192.168.0.1",
            metric=10,
        )
        """
        _response = self._raw_client.update_route(
            interface_name,
            index,
            destination=destination,
            gateway=gateway,
            metric=metric,
            request_options=request_options,
        )
        return _response.data

    def delete_route(
        self, interface_name: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.routing.delete_route(
            interface_name="interfaceName",
            index=1,
        )
        """
        _response = self._raw_client.delete_route(interface_name, index, request_options=request_options)
        return _response.data


class AsyncRoutingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRoutingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRoutingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRoutingClient
        """
        return self._raw_client

    async def list_routes(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IpRoutes:
        """
        Returns a list of all set routes

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IpRoutes
            Routing Table

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.list_routes(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_routes(interface_name, request_options=request_options)
        return _response.data

    async def add_route(
        self,
        interface_name: str,
        *,
        destination: str,
        gateway: str,
        metric: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Creating a new route

        Parameters
        ----------
        interface_name : str
            Name of interface

        destination : str
            Destination address or address space (CIDR Notation) for which this route is used. Default route is written as 0.0.0.0/0

        gateway : str
            Gateway which will be used to connect to the target network

        metric : typing.Optional[int]
            (optional) Metric indicates the associated cost of using the indicated route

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.add_route(
                interface_name="interfaceName",
                destination="192.168.0.0/24",
                gateway="192.168.0.1",
                metric=10,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_route(
            interface_name, destination=destination, gateway=gateway, metric=metric, request_options=request_options
        )
        return _response.data

    async def update_routes(
        self, interface_name: str, *, request: IpRoutes, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the interface routes

        Parameters
        ----------
        interface_name : str
            Name of interface

        request : IpRoutes

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, IpRoute

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.update_routes(
                interface_name="interfaceName",
                request=[
                    IpRoute(
                        destination="192.168.0.0/24",
                        gateway="192.168.0.1",
                        metric=10,
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_routes(
            interface_name, request=request, request_options=request_options
        )
        return _response.data

    async def get_route(
        self, interface_name: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> IpRoute:
        """
        Get a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        IpRoute
            The specific route

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.get_route(
                interface_name="interfaceName",
                index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_route(interface_name, index, request_options=request_options)
        return _response.data

    async def update_route(
        self,
        interface_name: str,
        index: int,
        *,
        destination: str,
        gateway: str,
        metric: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

        destination : str
            Destination address or address space (CIDR Notation) for which this route is used. Default route is written as 0.0.0.0/0

        gateway : str
            Gateway which will be used to connect to the target network

        metric : typing.Optional[int]
            (optional) Metric indicates the associated cost of using the indicated route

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.update_route(
                interface_name="interfaceName",
                index=1,
                destination="192.168.0.0/24",
                gateway="192.168.0.1",
                metric=10,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_route(
            interface_name,
            index,
            destination=destination,
            gateway=gateway,
            metric=metric,
            request_options=request_options,
        )
        return _response.data

    async def delete_route(
        self, interface_name: str, index: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific route

        Parameters
        ----------
        interface_name : str
            Name of interface

        index : int
            The index of an array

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.routing.delete_route(
                interface_name="interfaceName",
                index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_route(interface_name, index, request_options=request_options)
        return _response.data
