

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.cloud_provider import CloudProvider
from ..types.htc_cluster_status_response import HtcClusterStatusResponse
from ..types.htc_infra_resource import HtcInfraResource
from ..types.htc_region_admin_settings import HtcRegionAdminSettings
from ..types.supported_rescale_region import SupportedRescaleRegion
from .raw_client import AsyncRawProviderResourceClient, RawProviderResourceClient


class ProviderResourceClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProviderResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProviderResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProviderResourceClient
        """
        return self._raw_client

    def get_status_of_gcp_cluster(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcClusterStatusResponse:
        """
        This endpoint returns details about all GCP clusters that can run jobs for the specified HTC workspace

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcClusterStatusResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_resource.get_status_of_gcp_cluster(
            workspace_id="workspaceId",
        )
        """
        _response = self._raw_client.get_status_of_gcp_cluster(workspace_id, request_options=request_options)
        return _response.data

    def get_region_settings_for_all_regions(
        self,
        *,
        cloud_provider: typing.Optional[CloudProvider] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcInfraResource:
        """
        This endpoint will get HTC region settings for all regions

        Parameters
        ----------
        cloud_provider : typing.Optional[CloudProvider]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcInfraResource
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_resource.get_region_settings_for_all_regions()
        """
        _response = self._raw_client.get_region_settings_for_all_regions(
            cloud_provider=cloud_provider, enabled=enabled, request_options=request_options
        )
        return _response.data

    def get_region_settings_for_a_region(
        self, region: SupportedRescaleRegion, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRegionAdminSettings:
        """
        This endpoint will get HTC region settings for a specific region

        Parameters
        ----------
        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionAdminSettings
            Ok

        Examples
        --------
        from fern import FernApi, SupportedRescaleRegion

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.provider_resource.get_region_settings_for_a_region(
            region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
        )
        """
        _response = self._raw_client.get_region_settings_for_a_region(region, request_options=request_options)
        return _response.data


class AsyncProviderResourceClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProviderResourceClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProviderResourceClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProviderResourceClient
        """
        return self._raw_client

    async def get_status_of_gcp_cluster(
        self, workspace_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcClusterStatusResponse:
        """
        This endpoint returns details about all GCP clusters that can run jobs for the specified HTC workspace

        Parameters
        ----------
        workspace_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcClusterStatusResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_resource.get_status_of_gcp_cluster(
                workspace_id="workspaceId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_status_of_gcp_cluster(workspace_id, request_options=request_options)
        return _response.data

    async def get_region_settings_for_all_regions(
        self,
        *,
        cloud_provider: typing.Optional[CloudProvider] = None,
        enabled: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HtcInfraResource:
        """
        This endpoint will get HTC region settings for all regions

        Parameters
        ----------
        cloud_provider : typing.Optional[CloudProvider]

        enabled : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcInfraResource
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_resource.get_region_settings_for_all_regions()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_region_settings_for_all_regions(
            cloud_provider=cloud_provider, enabled=enabled, request_options=request_options
        )
        return _response.data

    async def get_region_settings_for_a_region(
        self, region: SupportedRescaleRegion, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HtcRegionAdminSettings:
        """
        This endpoint will get HTC region settings for a specific region

        Parameters
        ----------
        region : SupportedRescaleRegion

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HtcRegionAdminSettings
            Ok

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SupportedRescaleRegion

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.provider_resource.get_region_settings_for_a_region(
                region=SupportedRescaleRegion.AWS_AP_SOUTHEAST1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_region_settings_for_a_region(region, request_options=request_options)
        return _response.data
