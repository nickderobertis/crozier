

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.vault_api_response import VaultApiResponse
from ..types.vault_wrapped_response import VaultWrappedResponse
from .raw_client import AsyncRawWrappingClient, RawWrappingClient
from .types.lookup_response import LookupResponse


OMIT = typing.cast(typing.Any, ...)


class WrappingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawWrappingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawWrappingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawWrappingClient
        """
        return self._raw_client

    def wrap(
        self,
        *,
        request: typing.Dict[str, typing.Any],
        vault_wrap_ttl: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultWrappedResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        vault_wrap_ttl : typing.Optional[str]
            Use the X-Vault-Wrap-TTL header with any Vault API call where you want to wrap the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultWrappedResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.wrapping.wrap(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.wrap(
            request=request, vault_wrap_ttl=vault_wrap_ttl, request_options=request_options
        )
        return _response.data

    def rewrap(self, *, token: str, request_options: typing.Optional[RequestOptions] = None) -> VaultWrappedResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultWrappedResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.wrapping.rewrap(
            token="token",
        )
        """
        _response = self._raw_client.rewrap(token=token, request_options=request_options)
        return _response.data

    def unwrap(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultApiResponse:
        """
        Parameters
        ----------
        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultApiResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.wrapping.unwrap()
        """
        _response = self._raw_client.unwrap(token=token, request_options=request_options)
        return _response.data

    def lookup(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LookupResponse:
        """
        Parameters
        ----------
        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LookupResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )
        client.wrapping.lookup()
        """
        _response = self._raw_client.lookup(token=token, request_options=request_options)
        return _response.data


class AsyncWrappingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawWrappingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawWrappingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawWrappingClient
        """
        return self._raw_client

    async def wrap(
        self,
        *,
        request: typing.Dict[str, typing.Any],
        vault_wrap_ttl: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> VaultWrappedResponse:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

        vault_wrap_ttl : typing.Optional[str]
            Use the X-Vault-Wrap-TTL header with any Vault API call where you want to wrap the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultWrappedResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.wrapping.wrap(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.wrap(
            request=request, vault_wrap_ttl=vault_wrap_ttl, request_options=request_options
        )
        return _response.data

    async def rewrap(
        self, *, token: str, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultWrappedResponse:
        """
        Parameters
        ----------
        token : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultWrappedResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.wrapping.rewrap(
                token="token",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rewrap(token=token, request_options=request_options)
        return _response.data

    async def unwrap(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> VaultApiResponse:
        """
        Parameters
        ----------
        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VaultApiResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.wrapping.unwrap()


        asyncio.run(main())
        """
        _response = await self._raw_client.unwrap(token=token, request_options=request_options)
        return _response.data

    async def lookup(
        self, *, token: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> LookupResponse:
        """
        Parameters
        ----------
        token : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LookupResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            vault_token="YOUR_VAULT_TOKEN",
        )


        async def main() -> None:
            await client.wrapping.lookup()


        asyncio.run(main())
        """
        _response = await self._raw_client.lookup(token=token, request_options=request_options)
        return _response.data
