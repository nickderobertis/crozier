

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.interface_names import InterfaceNames
from .raw_client import AsyncRawBridgesClient, RawBridgesClient


OMIT = typing.cast(typing.Any, ...)


class BridgesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawBridgesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawBridgesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawBridgesClient
        """
        return self._raw_client

    def get_bridged_interfaces(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceNames:
        """
        Returns names of interfaces which are part of the bridge.

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterfaceNames
            Information which interfaces are bridged

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.bridges.get_bridged_interfaces(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_bridged_interfaces(interface_name, request_options=request_options)
        return _response.data

    def set_bridged_interfaces(
        self, interface_name: str, *, request: InterfaceNames, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Change the interfaces that are bridged.

        Parameters
        ----------
        interface_name : str
            Name of interface

        request : InterfaceNames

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
        client.bridges.set_bridged_interfaces(
            interface_name="interfaceName",
            request=["eth0", "eth1"],
        )
        """
        _response = self._raw_client.set_bridged_interfaces(
            interface_name, request=request, request_options=request_options
        )
        return _response.data


class AsyncBridgesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawBridgesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawBridgesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawBridgesClient
        """
        return self._raw_client

    async def get_bridged_interfaces(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> InterfaceNames:
        """
        Returns names of interfaces which are part of the bridge.

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        InterfaceNames
            Information which interfaces are bridged

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.bridges.get_bridged_interfaces(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_bridged_interfaces(interface_name, request_options=request_options)
        return _response.data

    async def set_bridged_interfaces(
        self, interface_name: str, *, request: InterfaceNames, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Change the interfaces that are bridged.

        Parameters
        ----------
        interface_name : str
            Name of interface

        request : InterfaceNames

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
            await client.bridges.set_bridged_interfaces(
                interface_name="interfaceName",
                request=["eth0", "eth1"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_bridged_interfaces(
            interface_name, request=request, request_options=request_options
        )
        return _response.data
