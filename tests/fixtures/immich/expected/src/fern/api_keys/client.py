

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key_create_response_dto import ApiKeyCreateResponseDto
from ..types.api_key_response_dto import ApiKeyResponseDto
from ..types.permission import Permission
from .raw_client import AsyncRawApiKeysClient, RawApiKeysClient


OMIT = typing.cast(typing.Any, ...)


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

    def get_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApiKeyResponseDto]:
        """
        Retrieve all API keys of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKeyResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.get_api_keys()
        """
        _response = self._raw_client.get_api_keys(request_options=request_options)
        return _response.data

    def create_api_key(
        self,
        *,
        permissions: typing.Sequence[Permission],
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponseDto:
        """
        Creates a new API key. It will be limited to the permissions specified.

        Parameters
        ----------
        permissions : typing.Sequence[Permission]
            List of permissions

        name : typing.Optional[str]
            API key name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponseDto


        Examples
        --------
        from fern import FernApi, Permission

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.create_api_key(
            permissions=[Permission.ALL],
        )
        """
        _response = self._raw_client.create_api_key(permissions=permissions, name=name, request_options=request_options)
        return _response.data

    def get_my_api_key(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyResponseDto:
        """
        Retrieve the API key that is used to access this endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.get_my_api_key()
        """
        _response = self._raw_client.get_my_api_key(request_options=request_options)
        return _response.data

    def get_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyResponseDto:
        """
        Retrieve an API key by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.get_api_key(
            id="id",
        )
        """
        _response = self._raw_client.get_api_key(id, request_options=request_options)
        return _response.data

    def update_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyResponseDto:
        """
        Updates the name and permissions of an API key by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

        name : typing.Optional[str]
            API key name

        permissions : typing.Optional[typing.Sequence[Permission]]
            List of permissions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.update_api_key(
            id="id",
        )
        """
        _response = self._raw_client.update_api_key(
            id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    def delete_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes an API key identified by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.delete_api_key(
            id="id",
        )
        """
        _response = self._raw_client.delete_api_key(id, request_options=request_options)
        return _response.data

    def rotate_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyCreateResponseDto:
        """
        Generates a new secret for an API key, immediately invalidating the previous one. The current user must own this API key.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.api_keys.rotate_api_key(
            id="id",
        )
        """
        _response = self._raw_client.rotate_api_key(id, request_options=request_options)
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

    async def get_api_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApiKeyResponseDto]:
        """
        Retrieve all API keys of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKeyResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.get_api_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_keys(request_options=request_options)
        return _response.data

    async def create_api_key(
        self,
        *,
        permissions: typing.Sequence[Permission],
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyCreateResponseDto:
        """
        Creates a new API key. It will be limited to the permissions specified.

        Parameters
        ----------
        permissions : typing.Sequence[Permission]
            List of permissions

        name : typing.Optional[str]
            API key name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, Permission

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.create_api_key(
                permissions=[Permission.ALL],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_api_key(
            permissions=permissions, name=name, request_options=request_options
        )
        return _response.data

    async def get_my_api_key(self, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyResponseDto:
        """
        Retrieve the API key that is used to access this endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.get_my_api_key()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_api_key(request_options=request_options)
        return _response.data

    async def get_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyResponseDto:
        """
        Retrieve an API key by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.get_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_key(id, request_options=request_options)
        return _response.data

    async def update_api_key(
        self,
        id: str,
        *,
        name: typing.Optional[str] = OMIT,
        permissions: typing.Optional[typing.Sequence[Permission]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ApiKeyResponseDto:
        """
        Updates the name and permissions of an API key by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

        name : typing.Optional[str]
            API key name

        permissions : typing.Optional[typing.Sequence[Permission]]
            List of permissions

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.update_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_api_key(
            id, name=name, permissions=permissions, request_options=request_options
        )
        return _response.data

    async def delete_api_key(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes an API key identified by its ID. The current user must own this API key.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.delete_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_api_key(id, request_options=request_options)
        return _response.data

    async def rotate_api_key(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKeyCreateResponseDto:
        """
        Generates a new secret for an API key, immediately invalidating the previous one. The current user must own this API key.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.api_keys.rotate_api_key(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.rotate_api_key(id, request_options=request_options)
        return _response.data
