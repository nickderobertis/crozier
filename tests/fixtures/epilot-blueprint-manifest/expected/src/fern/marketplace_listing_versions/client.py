

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.marketplace_listing_version import MarketplaceListingVersion
from .raw_client import AsyncRawMarketplaceListingVersionsClient, RawMarketplaceListingVersionsClient
from .types.list_marketplace_listing_versions_response import ListMarketplaceListingVersionsResponse


OMIT = typing.cast(typing.Any, ...)


class MarketplaceListingVersionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawMarketplaceListingVersionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawMarketplaceListingVersionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawMarketplaceListingVersionsClient
        """
        return self._raw_client

    def list_marketplace_listing_versions(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceListingVersionsResponse:
        """
        List all versions for a listing, newest first

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceListingVersionsResponse
            List of versions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listing_versions.list_marketplace_listing_versions(
            listing_id="listing_id",
        )
        """
        _response = self._raw_client.list_marketplace_listing_versions(listing_id, request_options=request_options)
        return _response.data

    def create_marketplace_listing_version(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MarketplaceListingVersion:
        """
        Create a draft version; auto-snapshots resources, requiredFeatures, recommendedApps from current blueprint

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Draft version created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listing_versions.create_marketplace_listing_version(
            listing_id="listing_id",
        )
        """
        _response = self._raw_client.create_marketplace_listing_version(listing_id, request_options=request_options)
        return _response.data

    def update_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        update_note: typing.Optional[str] = OMIT,
        required_features: typing.Optional[typing.Sequence[str]] = OMIT,
        recommended_apps: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListingVersion:
        """
        Update updateNote, requiredFeatures, or recommendedApps on a draft version

        Parameters
        ----------
        listing_id : str

        version_id : str

        update_note : typing.Optional[str]

        required_features : typing.Optional[typing.Sequence[str]]

        recommended_apps : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Updated version

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listing_versions.update_marketplace_listing_version(
            listing_id="listing_id",
            version_id="version_id",
        )
        """
        _response = self._raw_client.update_marketplace_listing_version(
            listing_id,
            version_id,
            update_note=update_note,
            required_features=required_features,
            recommended_apps=recommended_apps,
            request_options=request_options,
        )
        return _response.data

    def publish_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        version_name: str,
        update_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListingVersion:
        """
        Publish a draft version; archives the previous live version

        Parameters
        ----------
        listing_id : str

        version_id : str

        version_name : str

        update_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Published version

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.marketplace_listing_versions.publish_marketplace_listing_version(
            listing_id="listing_id",
            version_id="version_id",
            version_name="version_name",
        )
        """
        _response = self._raw_client.publish_marketplace_listing_version(
            listing_id, version_id, version_name=version_name, update_note=update_note, request_options=request_options
        )
        return _response.data


class AsyncMarketplaceListingVersionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawMarketplaceListingVersionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawMarketplaceListingVersionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawMarketplaceListingVersionsClient
        """
        return self._raw_client

    async def list_marketplace_listing_versions(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ListMarketplaceListingVersionsResponse:
        """
        List all versions for a listing, newest first

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListMarketplaceListingVersionsResponse
            List of versions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listing_versions.list_marketplace_listing_versions(
                listing_id="listing_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_marketplace_listing_versions(
            listing_id, request_options=request_options
        )
        return _response.data

    async def create_marketplace_listing_version(
        self, listing_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> MarketplaceListingVersion:
        """
        Create a draft version; auto-snapshots resources, requiredFeatures, recommendedApps from current blueprint

        Parameters
        ----------
        listing_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Draft version created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listing_versions.create_marketplace_listing_version(
                listing_id="listing_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_marketplace_listing_version(
            listing_id, request_options=request_options
        )
        return _response.data

    async def update_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        update_note: typing.Optional[str] = OMIT,
        required_features: typing.Optional[typing.Sequence[str]] = OMIT,
        recommended_apps: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListingVersion:
        """
        Update updateNote, requiredFeatures, or recommendedApps on a draft version

        Parameters
        ----------
        listing_id : str

        version_id : str

        update_note : typing.Optional[str]

        required_features : typing.Optional[typing.Sequence[str]]

        recommended_apps : typing.Optional[typing.Sequence[str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Updated version

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listing_versions.update_marketplace_listing_version(
                listing_id="listing_id",
                version_id="version_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_marketplace_listing_version(
            listing_id,
            version_id,
            update_note=update_note,
            required_features=required_features,
            recommended_apps=recommended_apps,
            request_options=request_options,
        )
        return _response.data

    async def publish_marketplace_listing_version(
        self,
        listing_id: str,
        version_id: str,
        *,
        version_name: str,
        update_note: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> MarketplaceListingVersion:
        """
        Publish a draft version; archives the previous live version

        Parameters
        ----------
        listing_id : str

        version_id : str

        version_name : str

        update_note : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        MarketplaceListingVersion
            Published version

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.marketplace_listing_versions.publish_marketplace_listing_version(
                listing_id="listing_id",
                version_id="version_id",
                version_name="version_name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.publish_marketplace_listing_version(
            listing_id, version_id, version_name=version_name, update_note=update_note, request_options=request_options
        )
        return _response.data
