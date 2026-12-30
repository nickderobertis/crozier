

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_all_addresses_response import GetAllAddressesResponse
from .raw_client import AsyncRawAddressesClient, RawAddressesClient


OMIT = typing.cast(typing.Any, ...)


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

    def get_all_addresses(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetAllAddressesResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllAddressesResponse
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.addresses.get_all_addresses()
        """
        _response = self._raw_client.get_all_addresses(request_options=request_options)
        return _response.data

    def add_address(self, *, address: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        address : str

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
        client.addresses.add_address(
            address="address",
        )
        """
        _response = self._raw_client.add_address(address=address, request_options=request_options)
        return _response.data

    def delete_address(self, address: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        address : str
            ID of address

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
        client.addresses.delete_address(
            address="address",
        )
        """
        _response = self._raw_client.delete_address(address, request_options=request_options)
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

    async def get_all_addresses(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAllAddressesResponse:
        """


        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAllAddressesResponse
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.addresses.get_all_addresses()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_addresses(request_options=request_options)
        return _response.data

    async def add_address(self, *, address: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        address : str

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
            await client.addresses.add_address(
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.add_address(address=address, request_options=request_options)
        return _response.data

    async def delete_address(self, address: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """


        Parameters
        ----------
        address : str
            ID of address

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
            await client.addresses.delete_address(
                address="address",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_address(address, request_options=request_options)
        return _response.data
