

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_keys_response import ApiKeysResponse
from ..types.unmasked_api_key_read import UnmaskedApiKeyRead
from .raw_client import AsyncRawApiKeyClient, RawApiKeyClient


OMIT = typing.cast(typing.Any, ...)


class ApiKeyClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiKeyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiKeyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiKeyClient
        """
        return self._raw_client

    def get_api_keys_route(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeysResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeysResponse
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_key.get_api_keys_route()
        """
        _response = self._raw_client.get_api_keys_route(request_options=request_options)
        return _response.data

    def create_api_key_route(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        last_used_at: typing.Optional[dt.datetime] = OMIT,
        total_uses: typing.Optional[int] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmaskedApiKeyRead:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        last_used_at : typing.Optional[dt.datetime]

        total_uses : typing.Optional[int]

        is_active : typing.Optional[bool]

        api_key : typing.Optional[str]

        user_id : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmaskedApiKeyRead
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_key.create_api_key_route()
        """
        _response = self._raw_client.create_api_key_route(
            name=name,
            last_used_at=last_used_at,
            total_uses=total_uses,
            is_active=is_active,
            api_key=api_key,
            user_id=user_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    def delete_api_key_route(
        self, api_key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        api_key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_key.delete_api_key_route(
            api_key_id="api_key_id",
        )
        """
        _response = self._raw_client.delete_api_key_route(api_key_id, request_options=request_options)
        return _response.data

    def save_store_api_key(
        self, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        api_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_key.save_store_api_key(
            api_key="api_key",
        )
        """
        _response = self._raw_client.save_store_api_key(api_key=api_key, request_options=request_options)
        return _response.data


class AsyncApiKeyClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiKeyClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiKeyClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiKeyClient
        """
        return self._raw_client

    async def get_api_keys_route(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeysResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeysResponse
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_key.get_api_keys_route()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_keys_route(request_options=request_options)
        return _response.data

    async def create_api_key_route(
        self,
        *,
        name: typing.Optional[str] = OMIT,
        last_used_at: typing.Optional[dt.datetime] = OMIT,
        total_uses: typing.Optional[int] = OMIT,
        is_active: typing.Optional[bool] = OMIT,
        api_key: typing.Optional[str] = OMIT,
        user_id: typing.Optional[str] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UnmaskedApiKeyRead:
        """
        Parameters
        ----------
        name : typing.Optional[str]

        last_used_at : typing.Optional[dt.datetime]

        total_uses : typing.Optional[int]

        is_active : typing.Optional[bool]

        api_key : typing.Optional[str]

        user_id : typing.Optional[str]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UnmaskedApiKeyRead
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_key.create_api_key_route()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_api_key_route(
            name=name,
            last_used_at=last_used_at,
            total_uses=total_uses,
            is_active=is_active,
            api_key=api_key,
            user_id=user_id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_api_key_route(
        self, api_key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        api_key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_key.delete_api_key_route(
                api_key_id="api_key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_key_route(api_key_id, request_options=request_options)
        return _response.data

    async def save_store_api_key(
        self, *, api_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Any:
        """
        Parameters
        ----------
        api_key : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Any
            Successful Response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_key.save_store_api_key(
                api_key="api_key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.save_store_api_key(api_key=api_key, request_options=request_options)
        return _response.data
