

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_relationship_uid import AssetRelationshipUid
from ..types.asset_uid import AssetUid
from ..types.external_relationship import ExternalRelationship
from ..types.external_relationship_target_service import ExternalRelationshipTargetService
from ..types.external_relationship_type import ExternalRelationshipType
from ..types.external_uid import ExternalUid
from ..types.operation_user_uid import OperationUserUid
from ..types.uid import Uid
from .raw_client import AsyncRawExternalRelationshipsClient, RawExternalRelationshipsClient


OMIT = typing.cast(typing.Any, ...)


class ExternalRelationshipsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawExternalRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawExternalRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawExternalRelationshipsClient
        """
        return self._raw_client

    def post_external_relationship(
        self,
        *,
        type: ExternalRelationshipType,
        source_asset_uid: AssetUid,
        target_uid: ExternalUid,
        target_service: ExternalRelationshipTargetService,
        starts_at: dt.datetime,
        uid: typing.Optional[AssetRelationshipUid] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalRelationship:
        """
        Creates a relationship between asset in AssetService and an external service.

        Parameters
        ----------
        type : ExternalRelationshipType
            Type of relationship between assets. The direction of reading is `sourceAsset` -- `type` -- `targetAsset`.

        source_asset_uid : AssetUid

        target_uid : ExternalUid

        target_service : ExternalRelationshipTargetService
            The type of the external service, holding the "target" entity.

        starts_at : dt.datetime
            The date-time at which the relationship between the source and target assets was observed to begin.

        uid : typing.Optional[AssetRelationshipUid]

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target assets was observed to end.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalRelationship
            A relationship between asset in AssetService and asset in an external service.

        Examples
        --------
        import datetime

        from fern import (
            ExternalRelationshipTargetService,
            ExternalRelationshipType,
            FernApi,
        )

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_relationships.post_external_relationship(
            type=ExternalRelationshipType.DISCOVERED_BY,
            source_asset_uid="sourceAssetUid",
            target_uid="targetUid",
            target_service=ExternalRelationshipTargetService.ASSET_DISCOVERY,
            starts_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.post_external_relationship(
            type=type,
            source_asset_uid=source_asset_uid,
            target_uid=target_uid,
            target_service=target_service,
            starts_at=starts_at,
            uid=uid,
            ends_at=ends_at,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    def delete_external_relationship(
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
        client.external_relationships.delete_external_relationship(
            asset_relationship_uid="assetRelationshipUid",
        )
        """
        _response = self._raw_client.delete_external_relationship(
            asset_relationship_uid, request_options=request_options
        )
        return _response.data

    def patch_external_relationship(
        self,
        asset_relationship_uid: Uid,
        *,
        starts_at: typing.Optional[dt.datetime] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalRelationship:
        """
        Updates a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

        starts_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset is observed to first begin.

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset was last observed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalRelationship
            A relationship between asset in AssetService and asset in an external service.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.external_relationships.patch_external_relationship(
            asset_relationship_uid="assetRelationshipUid",
        )
        """
        _response = self._raw_client.patch_external_relationship(
            asset_relationship_uid, starts_at=starts_at, ends_at=ends_at, request_options=request_options
        )
        return _response.data


class AsyncExternalRelationshipsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawExternalRelationshipsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawExternalRelationshipsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawExternalRelationshipsClient
        """
        return self._raw_client

    async def post_external_relationship(
        self,
        *,
        type: ExternalRelationshipType,
        source_asset_uid: AssetUid,
        target_uid: ExternalUid,
        target_service: ExternalRelationshipTargetService,
        starts_at: dt.datetime,
        uid: typing.Optional[AssetRelationshipUid] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        updated_at: typing.Optional[dt.datetime] = OMIT,
        updated_by: typing.Optional[OperationUserUid] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        created_by: typing.Optional[OperationUserUid] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalRelationship:
        """
        Creates a relationship between asset in AssetService and an external service.

        Parameters
        ----------
        type : ExternalRelationshipType
            Type of relationship between assets. The direction of reading is `sourceAsset` -- `type` -- `targetAsset`.

        source_asset_uid : AssetUid

        target_uid : ExternalUid

        target_service : ExternalRelationshipTargetService
            The type of the external service, holding the "target" entity.

        starts_at : dt.datetime
            The date-time at which the relationship between the source and target assets was observed to begin.

        uid : typing.Optional[AssetRelationshipUid]

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target assets was observed to end.

        updated_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource is updated.

        updated_by : typing.Optional[OperationUserUid]

        created_at : typing.Optional[dt.datetime]
            Automatically set by the server to the time the request was processed whenever the resource was created.

        created_by : typing.Optional[OperationUserUid]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalRelationship
            A relationship between asset in AssetService and asset in an external service.

        Examples
        --------
        import asyncio
        import datetime

        from fern import (
            AsyncFernApi,
            ExternalRelationshipTargetService,
            ExternalRelationshipType,
        )

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_relationships.post_external_relationship(
                type=ExternalRelationshipType.DISCOVERED_BY,
                source_asset_uid="sourceAssetUid",
                target_uid="targetUid",
                target_service=ExternalRelationshipTargetService.ASSET_DISCOVERY,
                starts_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.post_external_relationship(
            type=type,
            source_asset_uid=source_asset_uid,
            target_uid=target_uid,
            target_service=target_service,
            starts_at=starts_at,
            uid=uid,
            ends_at=ends_at,
            updated_at=updated_at,
            updated_by=updated_by,
            created_at=created_at,
            created_by=created_by,
            request_options=request_options,
        )
        return _response.data

    async def delete_external_relationship(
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
            await client.external_relationships.delete_external_relationship(
                asset_relationship_uid="assetRelationshipUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_external_relationship(
            asset_relationship_uid, request_options=request_options
        )
        return _response.data

    async def patch_external_relationship(
        self,
        asset_relationship_uid: Uid,
        *,
        starts_at: typing.Optional[dt.datetime] = OMIT,
        ends_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ExternalRelationship:
        """
        Updates a relationship between a two assets.

        Parameters
        ----------
        asset_relationship_uid : Uid
            Unique identifier for a relationship between assets.

        starts_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset is observed to first begin.

        ends_at : typing.Optional[dt.datetime]
            The date-time at which the relationship between the source and target asset was last observed.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ExternalRelationship
            A relationship between asset in AssetService and asset in an external service.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.external_relationships.patch_external_relationship(
                asset_relationship_uid="assetRelationshipUid",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.patch_external_relationship(
            asset_relationship_uid, starts_at=starts_at, ends_at=ends_at, request_options=request_options
        )
        return _response.data
