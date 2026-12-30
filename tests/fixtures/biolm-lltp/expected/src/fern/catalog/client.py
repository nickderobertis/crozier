

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.provider_manifest import ProviderManifest
from .raw_client import AsyncRawCatalogClient, RawCatalogClient


class CatalogClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCatalogClient
        """
        return self._raw_client

    def get_catalog(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProviderManifest:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderManifest
            Successful response

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.catalog.get_catalog()
        """
        _response = self._raw_client.get_catalog(request_options=request_options)
        return _response.data


class AsyncCatalogClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCatalogClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCatalogClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCatalogClient
        """
        return self._raw_client

    async def get_catalog(self, *, request_options: typing.Optional[RequestOptions] = None) -> ProviderManifest:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ProviderManifest
            Successful response

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.catalog.get_catalog()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_catalog(request_options=request_options)
        return _response.data
