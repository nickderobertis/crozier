

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.string_collection_response import StringCollectionResponse
from ..types.thing_type_collection_response import ThingTypeCollectionResponse
from .raw_client import AsyncRawLookupClient, RawLookupClient


class LookupClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawLookupClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawLookupClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawLookupClient
        """
        return self._raw_client

    def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> StringCollectionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StringCollectionResponse
            Tags returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.lookup.get_tags()
        """
        _response = self._raw_client.get_tags(request_options=request_options)
        return _response.data

    def get_thing_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThingTypeCollectionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThingTypeCollectionResponse
            Thing types returned

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.lookup.get_thing_types()
        """
        _response = self._raw_client.get_thing_types(request_options=request_options)
        return _response.data


class AsyncLookupClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawLookupClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawLookupClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawLookupClient
        """
        return self._raw_client

    async def get_tags(self, *, request_options: typing.Optional[RequestOptions] = None) -> StringCollectionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        StringCollectionResponse
            Tags returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lookup.get_tags()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_tags(request_options=request_options)
        return _response.data

    async def get_thing_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ThingTypeCollectionResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ThingTypeCollectionResponse
            Thing types returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.lookup.get_thing_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_thing_types(request_options=request_options)
        return _response.data
