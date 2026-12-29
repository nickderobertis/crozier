

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.ip_addresses import IpAddresses
from .raw_client import AsyncRawAddressesClient, RawAddressesClient


class AddressesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAddressesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAddressesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAddressesClient
        """
        return self._raw_client

    def list_addresses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, IpAddresses]:
        """
        Returns a map of interfaces to their active addresses

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, IpAddresses]
            Map of interfaces to their active addresses

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.addresses.list_addresses()
        """
        _response = self._raw_client.list_addresses(request_options=request_options)
        return _response.data


class AsyncAddressesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAddressesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAddressesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAddressesClient
        """
        return self._raw_client

    async def list_addresses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, IpAddresses]:
        """
        Returns a map of interfaces to their active addresses

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, IpAddresses]
            Map of interfaces to their active addresses

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.addresses.list_addresses()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_addresses(request_options=request_options)
        return _response.data
