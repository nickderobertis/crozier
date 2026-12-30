

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.region_storage_option import RegionStorageOption
from ..types.supported_rescale_region import SupportedRescaleRegion
from .raw_client import AsyncRawStorageResourceClient, RawStorageResourceClient


class StorageResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawStorageResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawStorageResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawStorageResourceClient
        """
        return self._raw_client

    def get_regional_storages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RegionStorageOption]:
        """
        This endpoint will get storages in all enabled regions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegionStorageOption]
            Ok

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.storage_resource.get_regional_storages()
        """
        _response = self._raw_client.get_regional_storages(request_options=request_options)
        return _response.data

    def get_regional_storage(
        self, region: SupportedRescaleRegion, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegionStorageOption:
        """
        This endpoint will get a storage for a region

        Parameters
        ----------
        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionStorageOption
            Ok

        Examples
        --------
        from fern import FernApi, SupportedRescaleRegion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.storage_resource.get_regional_storage(
            region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.get_regional_storage(region, request_options=request_options)
        return _response.data


class AsyncStorageResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawStorageResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawStorageResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawStorageResourceClient
        """
        return self._raw_client

    async def get_regional_storages(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[RegionStorageOption]:
        """
        This endpoint will get storages in all enabled regions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[RegionStorageOption]
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.storage_resource.get_regional_storages()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_storages(request_options=request_options)
        return _response.data

    async def get_regional_storage(
        self, region: SupportedRescaleRegion, *, request_options: typing.Optional[RequestOptions] = None
    ) -> RegionStorageOption:
        """
        This endpoint will get a storage for a region

        Parameters
        ----------
        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        RegionStorageOption
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SupportedRescaleRegion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.storage_resource.get_regional_storage(
                region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_regional_storage(region, request_options=request_options)
        return _response.data
