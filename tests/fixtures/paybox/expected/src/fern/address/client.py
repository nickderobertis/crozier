

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawAddressClient, RawAddressClient
from .types.create_address_response import CreateAddressResponse
from .types.get_address_response import GetAddressResponse
from .types.update_response import UpdateResponse


OMIT = typing.cast(typing.Any, ...)


class AddressClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAddressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAddressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAddressClient
        """
        return self._raw_client

    def get_address(
        self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAddressResponse:
        """
        Address get endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAddressResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.address.get_address(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.get_address(authorization=authorization, request_options=request_options)
        return _response.data

    def create_address(
        self,
        *,
        authorization: str,
        eth: typing.Optional[str] = OMIT,
        sol: typing.Optional[str] = OMIT,
        bitcoin: typing.Optional[str] = OMIT,
        usdc: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
        """
        Address creation endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        eth : typing.Optional[str]

        sol : typing.Optional[str]

        bitcoin : typing.Optional[str]

        usdc : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAddressResponse
            created address

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.address.create_address(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.create_address(
            authorization=authorization, eth=eth, sol=sol, bitcoin=bitcoin, usdc=usdc, request_options=request_options
        )
        return _response.data

    def update(
        self,
        *,
        authorization: str,
        eth: typing.Optional[str] = OMIT,
        sol: typing.Optional[str] = OMIT,
        bitcoin: typing.Optional[str] = OMIT,
        usdc: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateResponse:
        """
        Address update endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        eth : typing.Optional[str]

        sol : typing.Optional[str]

        bitcoin : typing.Optional[str]

        usdc : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateResponse
            address updated

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.address.update(
            authorization="Authorization",
        )
        """
        _response = self._raw_client.update(
            authorization=authorization, eth=eth, sol=sol, bitcoin=bitcoin, usdc=usdc, request_options=request_options
        )
        return _response.data


class AsyncAddressClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAddressClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAddressClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAddressClient
        """
        return self._raw_client

    async def get_address(
        self, *, authorization: str, request_options: typing.Optional[RequestOptions] = None
    ) -> GetAddressResponse:
        """
        Address get endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetAddressResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.address.get_address(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_address(authorization=authorization, request_options=request_options)
        return _response.data

    async def create_address(
        self,
        *,
        authorization: str,
        eth: typing.Optional[str] = OMIT,
        sol: typing.Optional[str] = OMIT,
        bitcoin: typing.Optional[str] = OMIT,
        usdc: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateAddressResponse:
        """
        Address creation endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        eth : typing.Optional[str]

        sol : typing.Optional[str]

        bitcoin : typing.Optional[str]

        usdc : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateAddressResponse
            created address

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.address.create_address(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_address(
            authorization=authorization, eth=eth, sol=sol, bitcoin=bitcoin, usdc=usdc, request_options=request_options
        )
        return _response.data

    async def update(
        self,
        *,
        authorization: str,
        eth: typing.Optional[str] = OMIT,
        sol: typing.Optional[str] = OMIT,
        bitcoin: typing.Optional[str] = OMIT,
        usdc: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateResponse:
        """
        Address update endpoint

        Parameters
        ----------
        authorization : str
            Access token for authentication

        eth : typing.Optional[str]

        sol : typing.Optional[str]

        bitcoin : typing.Optional[str]

        usdc : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateResponse
            address updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.address.update(
                authorization="Authorization",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            authorization=authorization, eth=eth, sol=sol, bitcoin=bitcoin, usdc=usdc, request_options=request_options
        )
        return _response.data
