

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.api_key import ApiKey
from ..types.api_key_create import ApiKeyCreate
from .raw_client import AsyncRawCoreKeysClient, RawCoreKeysClient


OMIT = typing.cast(typing.Any, ...)


class CoreKeysClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoreKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoreKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoreKeysClient
        """
        return self._raw_client

    def get_a_collection_of_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApiKey]:
        """
        Get a collection of Keys

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKey]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_keys.get_a_collection_of_keys()
        """
        _response = self._raw_client.get_a_collection_of_keys(request_options=request_options)
        return _response.data

    def create_a_key(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyCreate:
        """
        Create a Key

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreate
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_keys.create_a_key(
            name="name",
        )
        """
        _response = self._raw_client.create_a_key(name=name, request_options=request_options)
        return _response.data

    def delete_an_api_key_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> ApiKey:
        """
        Delete an API Key by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKey
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.core_keys.delete_an_api_key_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_an_api_key_by_id(id, request_options=request_options)
        return _response.data


class AsyncCoreKeysClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoreKeysClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoreKeysClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoreKeysClient
        """
        return self._raw_client

    async def get_a_collection_of_keys(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[ApiKey]:
        """
        Get a collection of Keys

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[ApiKey]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_keys.get_a_collection_of_keys()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_collection_of_keys(request_options=request_options)
        return _response.data

    async def create_a_key(self, *, name: str, request_options: typing.Optional[RequestOptions] = None) -> ApiKeyCreate:
        """
        Create a Key

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKeyCreate
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_keys.create_a_key(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_key(name=name, request_options=request_options)
        return _response.data

    async def delete_an_api_key_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ApiKey:
        """
        Delete an API Key by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ApiKey
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.core_keys.delete_an_api_key_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_api_key_by_id(id, request_options=request_options)
        return _response.data
