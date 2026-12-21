

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.listing import Listing
from .raw_client import AsyncRawResourcesClient, RawResourcesClient
from .types.get_resources_request_f import GetResourcesRequestF


class ResourcesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawResourcesClient
        """
        return self._raw_client

    def get_resources(
        self,
        *,
        f: typing.Optional[GetResourcesRequestF] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Listing:
        """
        Parameters
        ----------
        f : typing.Optional[GetResourcesRequestF]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The resources.

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.resources.get_resources()
        """
        _response = self._raw_client.get_resources(f=f, request_options=request_options)
        return _response.data


class AsyncResourcesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawResourcesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawResourcesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawResourcesClient
        """
        return self._raw_client

    async def get_resources(
        self,
        *,
        f: typing.Optional[GetResourcesRequestF] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Listing:
        """
        Parameters
        ----------
        f : typing.Optional[GetResourcesRequestF]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Listing
            The resources.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.resources.get_resources()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_resources(f=f, request_options=request_options)
        return _response.data
