

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key import ApiKey
from ..types.success import Success
from .raw_client import AsyncRawSettingsClient, RawSettingsClient
from .types.post_api_settings_api_keys_response import PostApiSettingsApiKeysResponse


OMIT = typing.cast(typing.Any, ...)


class SettingsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSettingsClient
        """
        return self._raw_client

    def list_api_keys(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ApiKey]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKey]
            List of API keys (without hashes)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.list_api_keys()
        """
        _response = self._raw_client.list_api_keys(request_options=request_options)
        return _response.data

    def create_api_key(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiSettingsApiKeysResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiSettingsApiKeysResponse
            API key created (key shown only once)

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.create_api_key(
            name="name",
        )
        """
        _response = self._raw_client.create_api_key(name=name, request_options=request_options)
        return _response.data

    def revoke_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Key revoked

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.settings.revoke_api_key(
            id="id",
        )
        """
        _response = self._raw_client.revoke_api_key(id, request_options=request_options)
        return _response.data


class AsyncSettingsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSettingsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSettingsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSettingsClient
        """
        return self._raw_client

    async def list_api_keys(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[ApiKey]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKey]
            List of API keys (without hashes)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.list_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_api_keys(request_options=request_options)
        return _response.data

    async def create_api_key(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> PostApiSettingsApiKeysResponse:
        """
        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostApiSettingsApiKeysResponse
            API key created (key shown only once)

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.create_api_key(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_api_key(name=name, request_options=request_options)
        return _response.data

    async def revoke_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Success:
        """
        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Success
            Key revoked

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.settings.revoke_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_api_key(id, request_options=request_options)
        return _response.data
