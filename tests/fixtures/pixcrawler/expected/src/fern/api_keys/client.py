

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key_create_response import ApiKeyCreateResponse
from ..types.api_key_list_response import ApiKeyListResponse
from ..types.api_key_permission import ApiKeyPermission
from ..types.api_key_status import ApiKeyStatus
from .raw_client import AsyncRawApiKeysClient, RawApiKeysClient


class ApiKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawApiKeysClient
        """
        return self._raw_client

    def list_api_keys(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[ApiKeyStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyListResponse:
        """
        Retrieve all API keys for the authenticated user with pagination and filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        status : typing.Optional[ApiKeyStatus]
            Filter by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyListResponse
            Successfully retrieved API keys

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_keys.list_api_keys()
        """
        _response = self._raw_client.list_api_keys(
            skip=skip, limit=limit, status=status, request_options=request_options
        )
        return _response.data

    def create_api_key(
        self,
        *,
        name: str,
        permissions: typing.Optional[typing.Union[ApiKeyPermission, typing.Sequence[ApiKeyPermission]]] = None,
        rate_limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
        """
        Create a new API key for programmatic access with specified permissions and rate limits.

        Parameters
        ----------
        name : str
            Key name

        permissions : typing.Optional[typing.Union[ApiKeyPermission, typing.Sequence[ApiKeyPermission]]]
            List of permissions

        rate_limit : typing.Optional[int]
            Requests per hour limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponse
            API key created successfully

        Examples
        --------
        from fern import ApiKeyPermission, FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_keys.create_api_key(
            name="name",
            permissions=[ApiKeyPermission.READ],
        )
        """
        _response = self._raw_client.create_api_key(
            name=name, permissions=permissions, rate_limit=rate_limit, request_options=request_options
        )
        return _response.data

    def revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Revoke an API key to permanently disable it. This action cannot be undone.

        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            API key revoked successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_keys.revoke_api_key(
            key_id="key_id",
        )
        """
        _response = self._raw_client.revoke_api_key(key_id, request_options=request_options)
        return _response.data

    def get_api_key_usage(
        self, key_id: str, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve usage statistics for a specific API key.

        Parameters
        ----------
        key_id : str

        days : typing.Optional[int]
            Number of days to analyze (1-365)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successfully retrieved usage statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.api_keys.get_api_key_usage(
            key_id="key_id",
        )
        """
        _response = self._raw_client.get_api_key_usage(key_id, days=days, request_options=request_options)
        return _response.data


class AsyncApiKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawApiKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawApiKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawApiKeysClient
        """
        return self._raw_client

    async def list_api_keys(
        self,
        *,
        skip: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[ApiKeyStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyListResponse:
        """
        Retrieve all API keys for the authenticated user with pagination and filtering.

        Parameters
        ----------
        skip : typing.Optional[int]
            Number of items to skip for pagination

        limit : typing.Optional[int]
            Maximum items to return (max: 100)

        status : typing.Optional[ApiKeyStatus]
            Filter by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyListResponse
            Successfully retrieved API keys

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_keys.list_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_api_keys(
            skip=skip, limit=limit, status=status, request_options=request_options
        )
        return _response.data

    async def create_api_key(
        self,
        *,
        name: str,
        permissions: typing.Optional[typing.Union[ApiKeyPermission, typing.Sequence[ApiKeyPermission]]] = None,
        rate_limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponse:
        """
        Create a new API key for programmatic access with specified permissions and rate limits.

        Parameters
        ----------
        name : str
            Key name

        permissions : typing.Optional[typing.Union[ApiKeyPermission, typing.Sequence[ApiKeyPermission]]]
            List of permissions

        rate_limit : typing.Optional[int]
            Requests per hour limit

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponse
            API key created successfully

        Examples
        --------
        import asyncio

        from fern import ApiKeyPermission, AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_keys.create_api_key(
                name="name",
                permissions=[ApiKeyPermission.READ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_api_key(
            name=name, permissions=permissions, rate_limit=rate_limit, request_options=request_options
        )
        return _response.data

    async def revoke_api_key(
        self, key_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Revoke an API key to permanently disable it. This action cannot be undone.

        Parameters
        ----------
        key_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            API key revoked successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_keys.revoke_api_key(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.revoke_api_key(key_id, request_options=request_options)
        return _response.data

    async def get_api_key_usage(
        self, key_id: str, *, days: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Dict[str, typing.Any]:
        """
        Retrieve usage statistics for a specific API key.

        Parameters
        ----------
        key_id : str

        days : typing.Optional[int]
            Number of days to analyze (1-365)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.Dict[str, typing.Any]
            Successfully retrieved usage statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.api_keys.get_api_key_usage(
                key_id="key_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_key_usage(key_id, days=days, request_options=request_options)
        return _response.data
