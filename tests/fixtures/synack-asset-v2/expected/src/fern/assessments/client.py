

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_type import AssetType
from ..types.asset_uid import AssetUid
from ..types.gateway_id import GatewayId
from ..types.listing_asset import ListingAsset
from ..types.listing_uid import ListingUid
from ..types.organization_uid import OrganizationUid
from ..types.scope import Scope
from ..types.scope_rule import ScopeRule
from .raw_client import AsyncRawAssessmentsClient, RawAssessmentsClient


OMIT = typing.cast(typing.Any, ...)


class AssessmentsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssessmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssessmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssessmentsClient
        """
        return self._raw_client

    def put_listing_asset(
        self,
        listing_uid_: ListingUid,
        asset_uid_: AssetUid,
        *,
        asset_uid: typing.Optional[AssetUid] = OMIT,
        listing_uid: typing.Optional[ListingUid] = OMIT,
        scope: typing.Optional[Scope] = OMIT,
        scope_rules: typing.Optional[typing.Sequence[ScopeRule]] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingAsset:
        """
        Upsert assignment of an asset to a listing.

        Parameters
        ----------
        listing_uid_ : ListingUid
            Unique identifier for an listing.

        asset_uid_ : AssetUid
            Unique identifier for an asset.

        asset_uid : typing.Optional[AssetUid]

        listing_uid : typing.Optional[ListingUid]

        scope : typing.Optional[Scope]

        scope_rules : typing.Optional[typing.Sequence[ScopeRule]]
            Out of scope locations for this asset.

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the listing asset association was created.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the listing asset association is updated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListingAsset
            The assignment of an asset to an listing.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.put_listing_asset(
            listing_uid_="listingUid",
            asset_uid_="assetUid",
        )
        """
        _response = self._raw_client.put_listing_asset(
            listing_uid_,
            asset_uid_,
            asset_uid=asset_uid,
            listing_uid=listing_uid,
            scope=scope,
            scope_rules=scope_rules,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    def delete_listing_asset(
        self, listing_uid: ListingUid, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the assignment of an asset to a listing.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        asset_uid : AssetUid
            Unique identifier for an asset.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.delete_listing_asset(
            listing_uid="listingUid",
            asset_uid="assetUid",
        )
        """
        _response = self._raw_client.delete_listing_asset(listing_uid, asset_uid, request_options=request_options)
        return _response.data

    def delete_listing_assets(
        self,
        listing_uid: ListingUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete all the association of assets from a listing.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.delete_listing_assets(
            listing_uid="listingUid",
        )
        """
        _response = self._raw_client.delete_listing_assets(
            listing_uid, asset_type=asset_type, request_options=request_options
        )
        return _response.data

    def patch_listing_assets(
        self,
        listing_uid: ListingUid,
        *,
        add: typing.Optional[typing.Sequence[ListingAsset]] = OMIT,
        remove: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Associate or disassociate zero or more assets from a listing. Allows the caller to provide lists of assets to add to and/or remove from being associated with a listing. Unknown assets are ignored.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        add : typing.Optional[typing.Sequence[ListingAsset]]
            Asset UIDs to associate to the listing.

        remove : typing.Optional[typing.Sequence[AssetUid]]
            Asset UIDs to remove from the listing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.patch_listing_assets(
            listing_uid="listingUid",
        )
        """
        _response = self._raw_client.patch_listing_assets(
            listing_uid, add=add, remove=remove, request_options=request_options
        )
        return _response.data

    def patch_listing_gateways(
        self,
        organization_uid: OrganizationUid,
        listing_uid: ListingUid,
        *,
        gateway_id: GatewayId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Associate or disassociate gateway ID from a listing.
        Allows the caller to provide gateway ID to add to and/or remove from
        being associated with a listing. Gateway ID equals to `"nil"` would disassociate.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : ListingUid
            Unique identifier for an listing.

        gateway_id : GatewayId

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.patch_listing_gateways(
            organization_uid="organizationUid",
            listing_uid="listingUid",
            gateway_id="gatewayId",
        )
        """
        _response = self._raw_client.patch_listing_gateways(
            organization_uid, listing_uid, gateway_id=gateway_id, request_options=request_options
        )
        return _response.data

    def put_listing_assets_reset_scope_rules(
        self, listing_uid: ListingUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        For every asset associated with the listing, reset the scope rules to default rules

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.assessments.put_listing_assets_reset_scope_rules(
            listing_uid="listingUid",
        )
        """
        _response = self._raw_client.put_listing_assets_reset_scope_rules(listing_uid, request_options=request_options)
        return _response.data


class AsyncAssessmentsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssessmentsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssessmentsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssessmentsClient
        """
        return self._raw_client

    async def put_listing_asset(
        self,
        listing_uid_: ListingUid,
        asset_uid_: AssetUid,
        *,
        asset_uid: typing.Optional[AssetUid] = OMIT,
        listing_uid: typing.Optional[ListingUid] = OMIT,
        scope: typing.Optional[Scope] = OMIT,
        scope_rules: typing.Optional[typing.Sequence[ScopeRule]] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListingAsset:
        """
        Upsert assignment of an asset to a listing.

        Parameters
        ----------
        listing_uid_ : ListingUid
            Unique identifier for an listing.

        asset_uid_ : AssetUid
            Unique identifier for an asset.

        asset_uid : typing.Optional[AssetUid]

        listing_uid : typing.Optional[ListingUid]

        scope : typing.Optional[Scope]

        scope_rules : typing.Optional[typing.Sequence[ScopeRule]]
            Out of scope locations for this asset.

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the listing asset association was created.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the listing asset association is updated.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListingAsset
            The assignment of an asset to an listing.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.put_listing_asset(
                listing_uid_="listingUid",
                asset_uid_="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_listing_asset(
            listing_uid_,
            asset_uid_,
            asset_uid=asset_uid,
            listing_uid=listing_uid,
            scope=scope,
            scope_rules=scope_rules,
            created_at=created_at,
            updated_at=updated_at,
            request_options=request_options,
        )
        return _response.data

    async def delete_listing_asset(
        self, listing_uid: ListingUid, asset_uid: AssetUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete the assignment of an asset to a listing.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        asset_uid : AssetUid
            Unique identifier for an asset.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.delete_listing_asset(
                listing_uid="listingUid",
                asset_uid="assetUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_listing_asset(listing_uid, asset_uid, request_options=request_options)
        return _response.data

    async def delete_listing_assets(
        self,
        listing_uid: ListingUid,
        *,
        asset_type: typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete all the association of assets from a listing.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        asset_type : typing.Optional[typing.Union[AssetType, typing.Sequence[AssetType]]]
            Restrict the returned asset summaries to only assets of the specified type.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.delete_listing_assets(
                listing_uid="listingUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_listing_assets(
            listing_uid, asset_type=asset_type, request_options=request_options
        )
        return _response.data

    async def patch_listing_assets(
        self,
        listing_uid: ListingUid,
        *,
        add: typing.Optional[typing.Sequence[ListingAsset]] = OMIT,
        remove: typing.Optional[typing.Sequence[AssetUid]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Associate or disassociate zero or more assets from a listing. Allows the caller to provide lists of assets to add to and/or remove from being associated with a listing. Unknown assets are ignored.

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

        add : typing.Optional[typing.Sequence[ListingAsset]]
            Asset UIDs to associate to the listing.

        remove : typing.Optional[typing.Sequence[AssetUid]]
            Asset UIDs to remove from the listing.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.patch_listing_assets(
                listing_uid="listingUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_listing_assets(
            listing_uid, add=add, remove=remove, request_options=request_options
        )
        return _response.data

    async def patch_listing_gateways(
        self,
        organization_uid: OrganizationUid,
        listing_uid: ListingUid,
        *,
        gateway_id: GatewayId,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Associate or disassociate gateway ID from a listing.
        Allows the caller to provide gateway ID to add to and/or remove from
        being associated with a listing. Gateway ID equals to `"nil"` would disassociate.

        Parameters
        ----------
        organization_uid : OrganizationUid
            Unique identifier for an organization.

        listing_uid : ListingUid
            Unique identifier for an listing.

        gateway_id : GatewayId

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.patch_listing_gateways(
                organization_uid="organizationUid",
                listing_uid="listingUid",
                gateway_id="gatewayId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_listing_gateways(
            organization_uid, listing_uid, gateway_id=gateway_id, request_options=request_options
        )
        return _response.data

    async def put_listing_assets_reset_scope_rules(
        self, listing_uid: ListingUid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        For every asset associated with the listing, reset the scope rules to default rules

        Parameters
        ----------
        listing_uid : ListingUid
            Unique identifier for an listing.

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assessments.put_listing_assets_reset_scope_rules(
                listing_uid="listingUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.put_listing_assets_reset_scope_rules(
            listing_uid, request_options=request_options
        )
        return _response.data
