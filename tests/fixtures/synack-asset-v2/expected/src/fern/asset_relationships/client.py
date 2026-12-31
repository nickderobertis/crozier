

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.single_asset_relationship import SingleAssetRelationship
from ..types.uid import Uid
from .raw_client import AsyncRawAssetRelationshipsClient, RawAssetRelationshipsClient


OMIT = typing.cast(typing.Any, ...)


class AssetRelationshipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssetRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssetRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssetRelationshipsClient
        """
        return self._raw_client

    def post_asset_relationship(
        self, *, request: SingleAssetRelationship, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleAssetRelationship:
        """
        Creates a relationship between two assets.

        Parameters
        ----------
        request : SingleAssetRelationship

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAssetRelationship
            A relationship between two assets.

        Examples
        --------
        import datetime

        from fern import (
            DiscoveredByRelationshipAssetScanner,
            FernApi,
            SingleAssetRelationship_DiscoveredBy,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.asset_relationships.post_asset_relationship(
            request=SingleAssetRelationship_DiscoveredBy(
                source_asset_uid="sourceAssetUid",
                target_asset_uid="targetAssetUid",
                starts_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                asset_scanner=DiscoveredByRelationshipAssetScanner.BURP,
            ),
        )
        """
        _response = self._raw_client.post_asset_relationship(request=request, request_options=request_options)
        return _response.data

    def delete_asset_relationship(
        self, asset_relationship_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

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
        client.asset_relationships.delete_asset_relationship(
            asset_relationship_uid="assetRelationshipUid",
        )
        """
        _response = self._raw_client.delete_asset_relationship(asset_relationship_uid, request_options=request_options)
        return _response.data

    def patch_asset_relationship(
        self,
        asset_relationship_uid: Uid,
        *,
        if_match: str,
        starts_at: typing.Optional[dt.datetime] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleAssetRelationship:
        """
        Updates a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        starts_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset is observed to first begin.

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset was last observed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAssetRelationship
            A relationship between two assets.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.asset_relationships.patch_asset_relationship(
            asset_relationship_uid="assetRelationshipUid",
            if_match="If-Match",
        )
        """
        _response = self._raw_client.patch_asset_relationship(
            asset_relationship_uid,
            if_match=if_match,
            starts_at=starts_at,
            ends_at=ends_at,
            request_options=request_options,
        )
        return _response.data


class AsyncAssetRelationshipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssetRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssetRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssetRelationshipsClient
        """
        return self._raw_client

    async def post_asset_relationship(
        self, *, request: SingleAssetRelationship, request_options: typing.Optional[RequestOptions] = None
    ) -> SingleAssetRelationship:
        """
        Creates a relationship between two assets.

        Parameters
        ----------
        request : SingleAssetRelationship

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAssetRelationship
            A relationship between two assets.

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            DiscoveredByRelationshipAssetScanner,
            SingleAssetRelationship_DiscoveredBy,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.asset_relationships.post_asset_relationship(
                request=SingleAssetRelationship_DiscoveredBy(
                    source_asset_uid="sourceAssetUid",
                    target_asset_uid="targetAssetUid",
                    starts_at=datetime.datetime.fromisoformat(
                        "2024-01-15 09:30:00+00:00",
                    ),
                    asset_scanner=DiscoveredByRelationshipAssetScanner.BURP,
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_asset_relationship(request=request, request_options=request_options)
        return _response.data

    async def delete_asset_relationship(
        self, asset_relationship_uid: Uid, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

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
            await client.asset_relationships.delete_asset_relationship(
                asset_relationship_uid="assetRelationshipUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset_relationship(
            asset_relationship_uid, request_options=request_options
        )
        return _response.data

    async def patch_asset_relationship(
        self,
        asset_relationship_uid: Uid,
        *,
        if_match: str,
        starts_at: typing.Optional[dt.datetime] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SingleAssetRelationship:
        """
        Updates a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

        if_match : str
            Used to prevent the lost-update problem. The operation will only
            continue if the ETag of the resource matches the supplied value;
            other was a 412 status will be returned. Provide a returned
            ETag value or * to force the operation.

        starts_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset is observed to first begin.

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset was last observed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SingleAssetRelationship
            A relationship between two assets.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.asset_relationships.patch_asset_relationship(
                asset_relationship_uid="assetRelationshipUid",
                if_match="If-Match",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_asset_relationship(
            asset_relationship_uid,
            if_match=if_match,
            starts_at=starts_at,
            ends_at=ends_at,
            request_options=request_options,
        )
        return _response.data
