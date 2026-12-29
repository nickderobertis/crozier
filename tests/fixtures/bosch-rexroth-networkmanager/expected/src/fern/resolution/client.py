

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.name_server import NameServer
from .raw_client import AsyncRawResolutionClient, RawResolutionClient


OMIT = typing.cast(typing.Any, ...)


class ResolutionClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResolutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResolutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResolutionClient
        """
        return self._raw_client

    def list_name_servers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, NameServer]:
        """
        List of all name servers

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, NameServer]
            List of all name servers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.resolution.list_name_servers()
        """
        _response = self._raw_client.list_name_servers(request_options=request_options)
        return _response.data

    def get_name_server(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NameServer:
        """
        List of name servers of specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NameServer
            List of name servers of specific interface

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.resolution.get_name_server(
            interface_name="interfaceName",
        )
        """
        _response = self._raw_client.get_name_server(interface_name, request_options=request_options)
        return _response.data

    def update_name_server(
        self,
        interface_name: str,
        *,
        addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        search: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the nameservers of specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        addresses : typing.Optional[typing.Sequence[str]]

        search : typing.Optional[typing.Sequence[str]]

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
        client.resolution.update_name_server(
            interface_name="interfaceName",
            addresses=["8.8.8.8", "8.8.8.8"],
            search=["de.bosch.com", "de.bosch.com"],
        )
        """
        _response = self._raw_client.update_name_server(
            interface_name, addresses=addresses, search=search, request_options=request_options
        )
        return _response.data


class AsyncResolutionClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResolutionClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResolutionClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResolutionClient
        """
        return self._raw_client

    async def list_name_servers(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, NameServer]:
        """
        List of all name servers

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, NameServer]
            List of all name servers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resolution.list_name_servers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_name_servers(request_options=request_options)
        return _response.data

    async def get_name_server(
        self, interface_name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> NameServer:
        """
        List of name servers of specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NameServer
            List of name servers of specific interface

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.resolution.get_name_server(
                interface_name="interfaceName",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_name_server(interface_name, request_options=request_options)
        return _response.data

    async def update_name_server(
        self,
        interface_name: str,
        *,
        addresses: typing.Optional[typing.Sequence[str]] = OMIT,
        search: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Update the nameservers of specific interface

        Parameters
        ----------
        interface_name : str
            Name of interface

        addresses : typing.Optional[typing.Sequence[str]]

        search : typing.Optional[typing.Sequence[str]]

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
            await client.resolution.update_name_server(
                interface_name="interfaceName",
                addresses=["8.8.8.8", "8.8.8.8"],
                search=["de.bosch.com", "de.bosch.com"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_name_server(
            interface_name, addresses=addresses, search=search, request_options=request_options
        )
        return _response.data
