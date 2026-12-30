

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_bulk_upload_check_item import AssetBulkUploadCheckItem
from ..types.asset_bulk_upload_check_response_dto import AssetBulkUploadCheckResponseDto
from ..types.asset_edit_action_item_dto import AssetEditActionItemDto
from ..types.asset_edits_response_dto import AssetEditsResponseDto
from ..types.asset_job_name import AssetJobName
from ..types.asset_media_response_dto import AssetMediaResponseDto
from ..types.asset_media_size import AssetMediaSize
from ..types.asset_metadata_bulk_delete_item_dto import AssetMetadataBulkDeleteItemDto
from ..types.asset_metadata_bulk_response_dto import AssetMetadataBulkResponseDto
from ..types.asset_metadata_bulk_upsert_item_dto import AssetMetadataBulkUpsertItemDto
from ..types.asset_metadata_response_dto import AssetMetadataResponseDto
from ..types.asset_metadata_upsert_item_dto import AssetMetadataUpsertItemDto
from ..types.asset_ocr_response_dto import AssetOcrResponseDto
from ..types.asset_response_dto import AssetResponseDto
from ..types.asset_stats_response_dto import AssetStatsResponseDto
from ..types.asset_visibility import AssetVisibility
from .raw_client import AsyncRawAssetsClient, RawAssetsClient


OMIT = typing.cast(typing.Any, ...)


class AssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawAssetsClient
        """
        return self._raw_client

    def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_checksum: typing.Optional[str] = None,
        duration: typing.Optional[int] = OMIT,
        filename: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        live_photo_video_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.List[AssetMetadataUpsertItemDto]] = OMIT,
        sidecar_data: typing.Optional[core.File] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetMediaResponseDto:
        """
        Uploads a new asset to the server.

        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime
            File creation date

        file_modified_at : dt.datetime
            File modification date

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_checksum : typing.Optional[str]
            sha1 checksum that can be used for duplicate detection before the file is uploaded

        duration : typing.Optional[int]
            Duration in milliseconds (for videos)

        filename : typing.Optional[str]
            Filename

        is_favorite : typing.Optional[bool]
            Mark as favorite

        live_photo_video_id : typing.Optional[str]
            Live photo video ID

        metadata : typing.Optional[typing.List[AssetMetadataUpsertItemDto]]
            Asset metadata items

        sidecar_data : typing.Optional[core.File]
            See core.File for more documentation

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetMediaResponseDto
            Asset is a duplicate

        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.upload_asset(
            file_created_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
            file_modified_at=datetime.datetime.fromisoformat(
                "2024-01-15 09:30:00+00:00",
            ),
        )
        """
        _response = self._raw_client.upload_asset(
            asset_data=asset_data,
            file_created_at=file_created_at,
            file_modified_at=file_modified_at,
            key=key,
            slug=slug,
            immich_checksum=immich_checksum,
            duration=duration,
            filename=filename,
            is_favorite=is_favorite,
            live_photo_video_id=live_photo_video_id,
            metadata=metadata,
            sidecar_data=sidecar_data,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    def update_assets(
        self,
        *,
        ids: typing.Sequence[str],
        date_time_original: typing.Optional[str] = OMIT,
        date_time_relative: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        duplicate_id: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        rating: typing.Optional[int] = OMIT,
        time_zone: typing.Optional[str] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates multiple assets at the same time.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Asset IDs to update

        date_time_original : typing.Optional[str]
            Original date and time

        date_time_relative : typing.Optional[int]
            Relative time offset in minutes

        description : typing.Optional[str]
            Asset description

        duplicate_id : typing.Optional[str]
            Duplicate ID

        is_favorite : typing.Optional[bool]
            Mark as favorite

        latitude : typing.Optional[float]
            Latitude coordinate

        longitude : typing.Optional[float]
            Longitude coordinate

        rating : typing.Optional[int]
            Rating in range [1-5] (starred), -1 (rejected), or null (unrated)

        time_zone : typing.Optional[str]
            Time zone (IANA timezone)

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.update_assets(
            ids=["ids"],
        )
        """
        _response = self._raw_client.update_assets(
            ids=ids,
            date_time_original=date_time_original,
            date_time_relative=date_time_relative,
            description=description,
            duplicate_id=duplicate_id,
            is_favorite=is_favorite,
            latitude=latitude,
            longitude=longitude,
            rating=rating,
            time_zone=time_zone,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    def delete_assets(
        self,
        *,
        ids: typing.Sequence[str],
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes multiple assets at the same time.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

        force : typing.Optional[bool]
            Force delete even if in use

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.delete_assets(
            ids=["ids"],
        )
        """
        _response = self._raw_client.delete_assets(ids=ids, force=force, request_options=request_options)
        return _response.data

    def check_bulk_upload(
        self,
        *,
        assets: typing.Sequence[AssetBulkUploadCheckItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetBulkUploadCheckResponseDto:
        """
        Determine which assets have already been uploaded to the server based on their SHA1 checksums.

        Parameters
        ----------
        assets : typing.Sequence[AssetBulkUploadCheckItem]
            Assets to check

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetBulkUploadCheckResponseDto


        Examples
        --------
        from fern import AssetBulkUploadCheckItem, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.check_bulk_upload(
            assets=[
                AssetBulkUploadCheckItem(
                    checksum="checksum",
                    id="id",
                )
            ],
        )
        """
        _response = self._raw_client.check_bulk_upload(assets=assets, request_options=request_options)
        return _response.data

    def copy_asset(
        self,
        *,
        source_id: str,
        target_id: str,
        albums: typing.Optional[bool] = OMIT,
        favorite: typing.Optional[bool] = OMIT,
        shared_links: typing.Optional[bool] = OMIT,
        sidecar: typing.Optional[bool] = OMIT,
        stack: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Copy asset information like albums, tags, etc. from one asset to another.

        Parameters
        ----------
        source_id : str
            Source asset ID

        target_id : str
            Target asset ID

        albums : typing.Optional[bool]
            Copy album associations

        favorite : typing.Optional[bool]
            Copy favorite status

        shared_links : typing.Optional[bool]
            Copy shared links

        sidecar : typing.Optional[bool]
            Copy sidecar file

        stack : typing.Optional[bool]
            Copy stack association

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.copy_asset(
            source_id="sourceId",
            target_id="targetId",
        )
        """
        _response = self._raw_client.copy_asset(
            source_id=source_id,
            target_id=target_id,
            albums=albums,
            favorite=favorite,
            shared_links=shared_links,
            sidecar=sidecar,
            stack=stack,
            request_options=request_options,
        )
        return _response.data

    def run_asset_jobs(
        self,
        *,
        asset_ids: typing.Sequence[str],
        name: AssetJobName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Run a specific job on a set of assets.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        name : AssetJobName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AssetJobName, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.run_asset_jobs(
            asset_ids=["assetIds"],
            name=AssetJobName.REFRESH_FACES,
        )
        """
        _response = self._raw_client.run_asset_jobs(asset_ids=asset_ids, name=name, request_options=request_options)
        return _response.data

    def update_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetMetadataBulkResponseDto]:
        """
        Upsert metadata key-value pairs for multiple assets.

        Parameters
        ----------
        items : typing.Sequence[AssetMetadataBulkUpsertItemDto]
            Metadata items to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataBulkResponseDto]


        Examples
        --------
        from fern import AssetMetadataBulkUpsertItemDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.update_bulk_asset_metadata(
            items=[
                AssetMetadataBulkUpsertItemDto(
                    asset_id="assetId",
                    key="key",
                    value={"key": "value"},
                )
            ],
        )
        """
        _response = self._raw_client.update_bulk_asset_metadata(items=items, request_options=request_options)
        return _response.data

    def delete_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkDeleteItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete metadata key-value pairs for multiple assets.

        Parameters
        ----------
        items : typing.Sequence[AssetMetadataBulkDeleteItemDto]
            Metadata items to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import AssetMetadataBulkDeleteItemDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.delete_bulk_asset_metadata(
            items=[
                AssetMetadataBulkDeleteItemDto(
                    asset_id="assetId",
                    key="key",
                )
            ],
        )
        """
        _response = self._raw_client.delete_bulk_asset_metadata(items=items, request_options=request_options)
        return _response.data

    def get_asset_statistics(
        self,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStatsResponseDto:
        """
        Retrieve various statistics about the assets owned by the authenticated user.

        Parameters
        ----------
        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_trashed : typing.Optional[bool]
            Filter by trash status

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetStatsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_statistics()
        """
        _response = self._raw_client.get_asset_statistics(
            is_favorite=is_favorite, is_trashed=is_trashed, visibility=visibility, request_options=request_options
        )
        return _response.data

    def get_asset_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetResponseDto:
        """
        Retrieve detailed information about a specific asset.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_info(
            id="id",
        )
        """
        _response = self._raw_client.get_asset_info(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    def update_asset(
        self,
        id: str,
        *,
        date_time_original: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        live_photo_video_id: typing.Optional[str] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        rating: typing.Optional[int] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetResponseDto:
        """
        Update information of a specific asset.

        Parameters
        ----------
        id : str

        date_time_original : typing.Optional[str]
            Original date and time

        description : typing.Optional[str]
            Asset description

        is_favorite : typing.Optional[bool]
            Mark as favorite

        latitude : typing.Optional[float]
            Latitude coordinate

        live_photo_video_id : typing.Optional[str]
            Live photo video ID

        longitude : typing.Optional[float]
            Longitude coordinate

        rating : typing.Optional[int]
            Rating in range [1-5] (starred), -1 (rejected), or null (unrated)

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.update_asset(
            id="id",
        )
        """
        _response = self._raw_client.update_asset(
            id,
            date_time_original=date_time_original,
            description=description,
            is_favorite=is_favorite,
            latitude=latitude,
            live_photo_video_id=live_photo_video_id,
            longitude=longitude,
            rating=rating,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    def get_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetEditsResponseDto:
        """
        Retrieve a series of edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetEditsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_edits(
            id="id",
        )
        """
        _response = self._raw_client.get_asset_edits(id, request_options=request_options)
        return _response.data

    def edit_asset(
        self,
        id: str,
        *,
        edits: typing.Sequence[AssetEditActionItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetEditsResponseDto:
        """
        Apply a series of edit actions (crop, rotate, mirror) to the specified asset.

        Parameters
        ----------
        id : str

        edits : typing.Sequence[AssetEditActionItemDto]
            List of edit actions to apply (crop, rotate, or mirror)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetEditsResponseDto


        Examples
        --------
        from fern import (
            AssetEditAction,
            AssetEditActionItemDto,
            CropParameters,
            FernApi,
        )

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.edit_asset(
            id="id",
            edits=[
                AssetEditActionItemDto(
                    action=AssetEditAction.CROP,
                    parameters=CropParameters(
                        height=1,
                        width=1,
                        x=1,
                        y=1,
                    ),
                )
            ],
        )
        """
        _response = self._raw_client.edit_asset(id, edits=edits, request_options=request_options)
        return _response.data

    def remove_asset_edits(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes all edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.remove_asset_edits(
            id="id",
        )
        """
        _response = self._raw_client.remove_asset_edits(id, request_options=request_options)
        return _response.data

    def get_asset_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetMetadataResponseDto]:
        """
        Retrieve all metadata key-value pairs associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_metadata(
            id="id",
        )
        """
        _response = self._raw_client.get_asset_metadata(id, request_options=request_options)
        return _response.data

    def update_asset_metadata(
        self,
        id: str,
        *,
        items: typing.Sequence[AssetMetadataUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetMetadataResponseDto]:
        """
        Update or add metadata key-value pairs for the specified asset.

        Parameters
        ----------
        id : str

        items : typing.Sequence[AssetMetadataUpsertItemDto]
            Metadata items to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataResponseDto]


        Examples
        --------
        from fern import AssetMetadataUpsertItemDto, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.update_asset_metadata(
            id="id",
            items=[
                AssetMetadataUpsertItemDto(
                    key="key",
                    value={"key": "value"},
                )
            ],
        )
        """
        _response = self._raw_client.update_asset_metadata(id, items=items, request_options=request_options)
        return _response.data

    def get_asset_metadata_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetMetadataResponseDto:
        """
        Retrieve the value of a specific metadata key associated with the specified asset.

        Parameters
        ----------
        id : str
            Asset ID

        key : str
            Metadata key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetMetadataResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_metadata_by_key(
            id="id",
            key="key",
        )
        """
        _response = self._raw_client.get_asset_metadata_by_key(id, key, request_options=request_options)
        return _response.data

    def delete_asset_metadata(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific metadata key-value pair associated with the specified asset.

        Parameters
        ----------
        id : str
            Asset ID

        key : str
            Metadata key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.delete_asset_metadata(
            id="id",
            key="key",
        )
        """
        _response = self._raw_client.delete_asset_metadata(id, key, request_options=request_options)
        return _response.data

    def get_asset_ocr(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetOcrResponseDto]:
        """
        Retrieve all OCR (Optical Character Recognition) data associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetOcrResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_asset_ocr(
            id="id",
        )
        """
        _response = self._raw_client.get_asset_ocr(id, request_options=request_options)
        return _response.data

    def download_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Downloads the original file of the specified asset.

        Parameters
        ----------
        id : str

        edited : typing.Optional[bool]
            Return edited asset if available

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.download_asset(
            id, edited=edited, key=key, slug=slug, request_options=request_options
        ) as r:
            yield from r.data

    def view_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        size: typing.Optional[AssetMediaSize] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Retrieve the thumbnail image for the specified asset. Viewing the fullsize thumbnail might redirect to downloadAsset, which requires a different permission.

        Parameters
        ----------
        id : str

        edited : typing.Optional[bool]
            Return edited asset if available

        key : typing.Optional[str]

        size : typing.Optional[AssetMediaSize]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.view_asset(
            id, edited=edited, key=key, size=size, slug=slug, request_options=request_options
        ) as r:
            yield from r.data

    def play_asset_video(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Streams the video file for the specified asset. This endpoint also supports byte range requests.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.play_asset_video(id, key=key, slug=slug, request_options=request_options) as r:
            yield from r.data

    def get_main_playlist(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns an HLS main playlist with all available variants for the asset.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_main_playlist(
            id="id",
        )
        """
        _response = self._raw_client.get_main_playlist(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    def end_session(
        self,
        id: str,
        session_id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Releases server resources for the streaming session.

        Parameters
        ----------
        id : str

        session_id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.end_session(
            id="id",
            session_id="sessionId",
        )
        """
        _response = self._raw_client.end_session(id, session_id, key=key, slug=slug, request_options=request_options)
        return _response.data

    def get_media_playlist(
        self,
        id: str,
        session_id: str,
        variant_index: int,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_hls_pos: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns an HLS media playlist for one variant of the streaming session.

        Parameters
        ----------
        id : str

        session_id : str

        variant_index : int

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_hls_pos : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.assets.get_media_playlist(
            id="id",
            session_id="sessionId",
            variant_index=1,
        )
        """
        _response = self._raw_client.get_media_playlist(
            id,
            session_id,
            variant_index,
            key=key,
            slug=slug,
            immich_hls_pos=immich_hls_pos,
            request_options=request_options,
        )
        return _response.data

    def get_segment(
        self,
        id: str,
        session_id: str,
        variant_index: int,
        filename: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_hls_msn: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[bytes]:
        """
        Streams an HLS init segment (init.mp4) or media segment (seg_N.m4s).

        Parameters
        ----------
        id : str

        session_id : str

        variant_index : int

        filename : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_hls_msn : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.get_segment(
            id,
            session_id,
            variant_index,
            filename,
            key=key,
            slug=slug,
            immich_hls_msn=immich_hls_msn,
            request_options=request_options,
        ) as r:
            yield from r.data


class AsyncAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawAssetsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawAssetsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawAssetsClient
        """
        return self._raw_client

    async def upload_asset(
        self,
        *,
        asset_data: core.File,
        file_created_at: dt.datetime,
        file_modified_at: dt.datetime,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_checksum: typing.Optional[str] = None,
        duration: typing.Optional[int] = OMIT,
        filename: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        live_photo_video_id: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.List[AssetMetadataUpsertItemDto]] = OMIT,
        sidecar_data: typing.Optional[core.File] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetMediaResponseDto:
        """
        Uploads a new asset to the server.

        Parameters
        ----------
        asset_data : core.File
            See core.File for more documentation

        file_created_at : dt.datetime
            File creation date

        file_modified_at : dt.datetime
            File modification date

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_checksum : typing.Optional[str]
            sha1 checksum that can be used for duplicate detection before the file is uploaded

        duration : typing.Optional[int]
            Duration in milliseconds (for videos)

        filename : typing.Optional[str]
            Filename

        is_favorite : typing.Optional[bool]
            Mark as favorite

        live_photo_video_id : typing.Optional[str]
            Live photo video ID

        metadata : typing.Optional[typing.List[AssetMetadataUpsertItemDto]]
            Asset metadata items

        sidecar_data : typing.Optional[core.File]
            See core.File for more documentation

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetMediaResponseDto
            Asset is a duplicate

        Examples
        --------
        import asyncio
        import datetime

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.upload_asset(
                file_created_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
                file_modified_at=datetime.datetime.fromisoformat(
                    "2024-01-15 09:30:00+00:00",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.upload_asset(
            asset_data=asset_data,
            file_created_at=file_created_at,
            file_modified_at=file_modified_at,
            key=key,
            slug=slug,
            immich_checksum=immich_checksum,
            duration=duration,
            filename=filename,
            is_favorite=is_favorite,
            live_photo_video_id=live_photo_video_id,
            metadata=metadata,
            sidecar_data=sidecar_data,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    async def update_assets(
        self,
        *,
        ids: typing.Sequence[str],
        date_time_original: typing.Optional[str] = OMIT,
        date_time_relative: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        duplicate_id: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        rating: typing.Optional[int] = OMIT,
        time_zone: typing.Optional[str] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Updates multiple assets at the same time.

        Parameters
        ----------
        ids : typing.Sequence[str]
            Asset IDs to update

        date_time_original : typing.Optional[str]
            Original date and time

        date_time_relative : typing.Optional[int]
            Relative time offset in minutes

        description : typing.Optional[str]
            Asset description

        duplicate_id : typing.Optional[str]
            Duplicate ID

        is_favorite : typing.Optional[bool]
            Mark as favorite

        latitude : typing.Optional[float]
            Latitude coordinate

        longitude : typing.Optional[float]
            Longitude coordinate

        rating : typing.Optional[int]
            Rating in range [1-5] (starred), -1 (rejected), or null (unrated)

        time_zone : typing.Optional[str]
            Time zone (IANA timezone)

        visibility : typing.Optional[AssetVisibility]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.update_assets(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_assets(
            ids=ids,
            date_time_original=date_time_original,
            date_time_relative=date_time_relative,
            description=description,
            duplicate_id=duplicate_id,
            is_favorite=is_favorite,
            latitude=latitude,
            longitude=longitude,
            rating=rating,
            time_zone=time_zone,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    async def delete_assets(
        self,
        *,
        ids: typing.Sequence[str],
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Deletes multiple assets at the same time.

        Parameters
        ----------
        ids : typing.Sequence[str]
            IDs to process

        force : typing.Optional[bool]
            Force delete even if in use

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.delete_assets(
                ids=["ids"],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_assets(ids=ids, force=force, request_options=request_options)
        return _response.data

    async def check_bulk_upload(
        self,
        *,
        assets: typing.Sequence[AssetBulkUploadCheckItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetBulkUploadCheckResponseDto:
        """
        Determine which assets have already been uploaded to the server based on their SHA1 checksums.

        Parameters
        ----------
        assets : typing.Sequence[AssetBulkUploadCheckItem]
            Assets to check

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetBulkUploadCheckResponseDto


        Examples
        --------
        import asyncio

        from fern import AssetBulkUploadCheckItem, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.check_bulk_upload(
                assets=[
                    AssetBulkUploadCheckItem(
                        checksum="checksum",
                        id="id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.check_bulk_upload(assets=assets, request_options=request_options)
        return _response.data

    async def copy_asset(
        self,
        *,
        source_id: str,
        target_id: str,
        albums: typing.Optional[bool] = OMIT,
        favorite: typing.Optional[bool] = OMIT,
        shared_links: typing.Optional[bool] = OMIT,
        sidecar: typing.Optional[bool] = OMIT,
        stack: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Copy asset information like albums, tags, etc. from one asset to another.

        Parameters
        ----------
        source_id : str
            Source asset ID

        target_id : str
            Target asset ID

        albums : typing.Optional[bool]
            Copy album associations

        favorite : typing.Optional[bool]
            Copy favorite status

        shared_links : typing.Optional[bool]
            Copy shared links

        sidecar : typing.Optional[bool]
            Copy sidecar file

        stack : typing.Optional[bool]
            Copy stack association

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.copy_asset(
                source_id="sourceId",
                target_id="targetId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.copy_asset(
            source_id=source_id,
            target_id=target_id,
            albums=albums,
            favorite=favorite,
            shared_links=shared_links,
            sidecar=sidecar,
            stack=stack,
            request_options=request_options,
        )
        return _response.data

    async def run_asset_jobs(
        self,
        *,
        asset_ids: typing.Sequence[str],
        name: AssetJobName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Run a specific job on a set of assets.

        Parameters
        ----------
        asset_ids : typing.Sequence[str]
            Asset IDs

        name : AssetJobName

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AssetJobName, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.run_asset_jobs(
                asset_ids=["assetIds"],
                name=AssetJobName.REFRESH_FACES,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.run_asset_jobs(
            asset_ids=asset_ids, name=name, request_options=request_options
        )
        return _response.data

    async def update_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetMetadataBulkResponseDto]:
        """
        Upsert metadata key-value pairs for multiple assets.

        Parameters
        ----------
        items : typing.Sequence[AssetMetadataBulkUpsertItemDto]
            Metadata items to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataBulkResponseDto]


        Examples
        --------
        import asyncio

        from fern import AssetMetadataBulkUpsertItemDto, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.update_bulk_asset_metadata(
                items=[
                    AssetMetadataBulkUpsertItemDto(
                        asset_id="assetId",
                        key="key",
                        value={"key": "value"},
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_bulk_asset_metadata(items=items, request_options=request_options)
        return _response.data

    async def delete_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkDeleteItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete metadata key-value pairs for multiple assets.

        Parameters
        ----------
        items : typing.Sequence[AssetMetadataBulkDeleteItemDto]
            Metadata items to delete

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AssetMetadataBulkDeleteItemDto, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.delete_bulk_asset_metadata(
                items=[
                    AssetMetadataBulkDeleteItemDto(
                        asset_id="assetId",
                        key="key",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_bulk_asset_metadata(items=items, request_options=request_options)
        return _response.data

    async def get_asset_statistics(
        self,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStatsResponseDto:
        """
        Retrieve various statistics about the assets owned by the authenticated user.

        Parameters
        ----------
        is_favorite : typing.Optional[bool]
            Filter by favorite status

        is_trashed : typing.Optional[bool]
            Filter by trash status

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetStatsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_statistics()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_statistics(
            is_favorite=is_favorite, is_trashed=is_trashed, visibility=visibility, request_options=request_options
        )
        return _response.data

    async def get_asset_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetResponseDto:
        """
        Retrieve detailed information about a specific asset.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_info(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_info(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    async def update_asset(
        self,
        id: str,
        *,
        date_time_original: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_favorite: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        live_photo_video_id: typing.Optional[str] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        rating: typing.Optional[int] = OMIT,
        visibility: typing.Optional[AssetVisibility] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetResponseDto:
        """
        Update information of a specific asset.

        Parameters
        ----------
        id : str

        date_time_original : typing.Optional[str]
            Original date and time

        description : typing.Optional[str]
            Asset description

        is_favorite : typing.Optional[bool]
            Mark as favorite

        latitude : typing.Optional[float]
            Latitude coordinate

        live_photo_video_id : typing.Optional[str]
            Live photo video ID

        longitude : typing.Optional[float]
            Longitude coordinate

        rating : typing.Optional[int]
            Rating in range [1-5] (starred), -1 (rejected), or null (unrated)

        visibility : typing.Optional[AssetVisibility]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.update_asset(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_asset(
            id,
            date_time_original=date_time_original,
            description=description,
            is_favorite=is_favorite,
            latitude=latitude,
            live_photo_video_id=live_photo_video_id,
            longitude=longitude,
            rating=rating,
            visibility=visibility,
            request_options=request_options,
        )
        return _response.data

    async def get_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetEditsResponseDto:
        """
        Retrieve a series of edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetEditsResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_edits(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_edits(id, request_options=request_options)
        return _response.data

    async def edit_asset(
        self,
        id: str,
        *,
        edits: typing.Sequence[AssetEditActionItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetEditsResponseDto:
        """
        Apply a series of edit actions (crop, rotate, mirror) to the specified asset.

        Parameters
        ----------
        id : str

        edits : typing.Sequence[AssetEditActionItemDto]
            List of edit actions to apply (crop, rotate, or mirror)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetEditsResponseDto


        Examples
        --------
        import asyncio

        from fern import (
            AssetEditAction,
            AssetEditActionItemDto,
            AsyncFernApi,
            CropParameters,
        )

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.edit_asset(
                id="id",
                edits=[
                    AssetEditActionItemDto(
                        action=AssetEditAction.CROP,
                        parameters=CropParameters(
                            height=1,
                            width=1,
                            x=1,
                            y=1,
                        ),
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.edit_asset(id, edits=edits, request_options=request_options)
        return _response.data

    async def remove_asset_edits(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Removes all edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.remove_asset_edits(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_asset_edits(id, request_options=request_options)
        return _response.data

    async def get_asset_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetMetadataResponseDto]:
        """
        Retrieve all metadata key-value pairs associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_metadata(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_metadata(id, request_options=request_options)
        return _response.data

    async def update_asset_metadata(
        self,
        id: str,
        *,
        items: typing.Sequence[AssetMetadataUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[AssetMetadataResponseDto]:
        """
        Update or add metadata key-value pairs for the specified asset.

        Parameters
        ----------
        id : str

        items : typing.Sequence[AssetMetadataUpsertItemDto]
            Metadata items to upsert

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetMetadataResponseDto]


        Examples
        --------
        import asyncio

        from fern import AssetMetadataUpsertItemDto, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.update_asset_metadata(
                id="id",
                items=[
                    AssetMetadataUpsertItemDto(
                        key="key",
                        value={"key": "value"},
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_asset_metadata(id, items=items, request_options=request_options)
        return _response.data

    async def get_asset_metadata_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AssetMetadataResponseDto:
        """
        Retrieve the value of a specific metadata key associated with the specified asset.

        Parameters
        ----------
        id : str
            Asset ID

        key : str
            Metadata key

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AssetMetadataResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_metadata_by_key(
                id="id",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_metadata_by_key(id, key, request_options=request_options)
        return _response.data

    async def delete_asset_metadata(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete a specific metadata key-value pair associated with the specified asset.

        Parameters
        ----------
        id : str
            Asset ID

        key : str
            Metadata key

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.delete_asset_metadata(
                id="id",
                key="key",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_asset_metadata(id, key, request_options=request_options)
        return _response.data

    async def get_asset_ocr(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[AssetOcrResponseDto]:
        """
        Retrieve all OCR (Optical Character Recognition) data associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[AssetOcrResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_asset_ocr(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_asset_ocr(id, request_options=request_options)
        return _response.data

    async def download_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Downloads the original file of the specified asset.

        Parameters
        ----------
        id : str

        edited : typing.Optional[bool]
            Return edited asset if available

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.download_asset(
            id, edited=edited, key=key, slug=slug, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def view_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        size: typing.Optional[AssetMediaSize] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Retrieve the thumbnail image for the specified asset. Viewing the fullsize thumbnail might redirect to downloadAsset, which requires a different permission.

        Parameters
        ----------
        id : str

        edited : typing.Optional[bool]
            Return edited asset if available

        key : typing.Optional[str]

        size : typing.Optional[AssetMediaSize]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.view_asset(
            id, edited=edited, key=key, size=size, slug=slug, request_options=request_options
        ) as r:
            async for _chunk in r.data:
                yield _chunk

    async def play_asset_video(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams the video file for the specified asset. This endpoint also supports byte range requests.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.play_asset_video(id, key=key, slug=slug, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk

    async def get_main_playlist(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns an HLS main playlist with all available variants for the asset.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_main_playlist(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_main_playlist(id, key=key, slug=slug, request_options=request_options)
        return _response.data

    async def end_session(
        self,
        id: str,
        session_id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Releases server resources for the streaming session.

        Parameters
        ----------
        id : str

        session_id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.end_session(
                id="id",
                session_id="sessionId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.end_session(
            id, session_id, key=key, slug=slug, request_options=request_options
        )
        return _response.data

    async def get_media_playlist(
        self,
        id: str,
        session_id: str,
        variant_index: int,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_hls_pos: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Returns an HLS media playlist for one variant of the streaming session.

        Parameters
        ----------
        id : str

        session_id : str

        variant_index : int

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_hls_pos : typing.Optional[float]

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
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.assets.get_media_playlist(
                id="id",
                session_id="sessionId",
                variant_index=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_media_playlist(
            id,
            session_id,
            variant_index,
            key=key,
            slug=slug,
            immich_hls_pos=immich_hls_pos,
            request_options=request_options,
        )
        return _response.data

    async def get_segment(
        self,
        id: str,
        session_id: str,
        variant_index: int,
        filename: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        immich_hls_msn: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[bytes]:
        """
        Streams an HLS init segment (init.mp4) or media segment (seg_N.m4s).

        Parameters
        ----------
        id : str

        session_id : str

        variant_index : int

        filename : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        immich_hls_msn : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.get_segment(
            id,
            session_id,
            variant_index,
            filename,
            key=key,
            slug=slug,
            immich_hls_msn=immich_hls_msn,
            request_options=request_options,
        ) as r:
            async for _chunk in r.data:
                yield _chunk
