

import contextlib
import datetime as dt
import json
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param, jsonable_encoder
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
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
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAssetsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[AssetMediaResponseDto]:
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
        HttpResponse[AssetMediaResponseDto]
            Asset is a duplicate
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            data={
                "duration": duration,
                "fileCreatedAt": json.dumps(jsonable_encoder(file_created_at)),
                "fileModifiedAt": json.dumps(jsonable_encoder(file_modified_at)),
                "filename": filename,
                "isFavorite": is_favorite,
                "livePhotoVideoId": live_photo_video_id,
                "metadata": json.dumps(jsonable_encoder(metadata)) if metadata is not OMIT else OMIT,
                "visibility": visibility,
            },
            files={
                "assetData": asset_data,
                **({"sidecarData": sidecar_data} if sidecar_data is not None else {}),
            },
            headers={
                "x-immich-checksum": str(immich_checksum) if immich_checksum is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetMediaResponseDto,
                    parse_obj_as(
                        type_=AssetMediaResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets",
            method="PUT",
            json={
                "dateTimeOriginal": date_time_original,
                "dateTimeRelative": date_time_relative,
                "description": description,
                "duplicateId": duplicate_id,
                "ids": ids,
                "isFavorite": is_favorite,
                "latitude": latitude,
                "longitude": longitude,
                "rating": rating,
                "timeZone": time_zone,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_assets(
        self,
        *,
        ids: typing.Sequence[str],
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets",
            method="DELETE",
            json={
                "force": force,
                "ids": ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def check_bulk_upload(
        self,
        *,
        assets: typing.Sequence[AssetBulkUploadCheckItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetBulkUploadCheckResponseDto]:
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
        HttpResponse[AssetBulkUploadCheckResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/bulk-upload-check",
            method="POST",
            json={
                "assets": convert_and_respect_annotation_metadata(
                    object_=assets, annotation=typing.Sequence[AssetBulkUploadCheckItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetBulkUploadCheckResponseDto,
                    parse_obj_as(
                        type_=AssetBulkUploadCheckResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/copy",
            method="PUT",
            json={
                "albums": albums,
                "favorite": favorite,
                "sharedLinks": shared_links,
                "sidecar": sidecar,
                "sourceId": source_id,
                "stack": stack,
                "targetId": target_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def run_asset_jobs(
        self,
        *,
        asset_ids: typing.Sequence[str],
        name: AssetJobName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/jobs",
            method="POST",
            json={
                "assetIds": asset_ids,
                "name": name,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AssetMetadataBulkResponseDto]]:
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
        HttpResponse[typing.List[AssetMetadataBulkResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/metadata",
            method="PUT",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataBulkUpsertItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataBulkResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataBulkResponseDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkDeleteItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/metadata",
            method="DELETE",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataBulkDeleteItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_statistics(
        self,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetStatsResponseDto]:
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
        HttpResponse[AssetStatsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "assets/statistics",
            method="GET",
            params={
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "visibility": visibility,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetStatsResponseDto,
                    parse_obj_as(
                        type_=AssetStatsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetResponseDto]:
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
        HttpResponse[AssetResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetResponseDto,
                    parse_obj_as(
                        type_=AssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[AssetResponseDto]:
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
        HttpResponse[AssetResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}",
            method="PUT",
            json={
                "dateTimeOriginal": date_time_original,
                "description": description,
                "isFavorite": is_favorite,
                "latitude": latitude,
                "livePhotoVideoId": live_photo_video_id,
                "longitude": longitude,
                "rating": rating,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetResponseDto,
                    parse_obj_as(
                        type_=AssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AssetEditsResponseDto]:
        """
        Retrieve a series of edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AssetEditsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetEditsResponseDto,
                    parse_obj_as(
                        type_=AssetEditsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def edit_asset(
        self,
        id: str,
        *,
        edits: typing.Sequence[AssetEditActionItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetEditsResponseDto]:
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
        HttpResponse[AssetEditsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="PUT",
            json={
                "edits": convert_and_respect_annotation_metadata(
                    object_=edits, annotation=typing.Sequence[AssetEditActionItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetEditsResponseDto,
                    parse_obj_as(
                        type_=AssetEditsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def remove_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Removes all edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetMetadataResponseDto]]:
        """
        Retrieve all metadata key-value pairs associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetMetadataResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataResponseDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_asset_metadata(
        self,
        id: str,
        *,
        items: typing.Sequence[AssetMetadataUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AssetMetadataResponseDto]]:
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
        HttpResponse[typing.List[AssetMetadataResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata",
            method="PUT",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataUpsertItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataResponseDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_metadata_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AssetMetadataResponseDto]:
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
        HttpResponse[AssetMetadataResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata/{encode_path_param(key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetMetadataResponseDto,
                    parse_obj_as(
                        type_=AssetMetadataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_asset_metadata(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata/{encode_path_param(key)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_asset_ocr(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[AssetOcrResponseDto]]:
        """
        Retrieve all OCR (Optical Character Recognition) data associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AssetOcrResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/ocr",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetOcrResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetOcrResponseDto],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.contextmanager
    def download_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/original",
            method="GET",
            params={
                "edited": edited,
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def view_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        size: typing.Optional[AssetMediaSize] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/thumbnail",
            method="GET",
            params={
                "edited": edited,
                "key": key,
                "size": size,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    @contextlib.contextmanager
    def play_asset_video(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/video/playback",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()

    def get_main_playlist(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/main.m3u8",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def end_session(
        self,
        id: str,
        session_id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}",
            method="DELETE",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}/{encode_path_param(variant_index)}/playlist.m3u8",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            headers={
                "x-immich-hls-pos": str(immich_hls_pos) if immich_hls_pos is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.contextmanager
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
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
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
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}/{encode_path_param(variant_index)}/{encode_path_param(filename)}",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            headers={
                "x-immich-hls-msn": str(immich_hls_msn) if immich_hls_msn is not None else None,
            },
            request_options=request_options,
        ) as _response:

            def _stream() -> HttpResponse[typing.Iterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return HttpResponse(
                            response=_response, data=(_chunk for _chunk in _response.iter_bytes(chunk_size=_chunk_size))
                        )
                    _response.read()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield _stream()


class AsyncRawAssetsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[AssetMediaResponseDto]:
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
        AsyncHttpResponse[AssetMediaResponseDto]
            Asset is a duplicate
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets",
            method="POST",
            params={
                "key": key,
                "slug": slug,
            },
            data={
                "duration": duration,
                "fileCreatedAt": json.dumps(jsonable_encoder(file_created_at)),
                "fileModifiedAt": json.dumps(jsonable_encoder(file_modified_at)),
                "filename": filename,
                "isFavorite": is_favorite,
                "livePhotoVideoId": live_photo_video_id,
                "metadata": json.dumps(jsonable_encoder(metadata)) if metadata is not OMIT else OMIT,
                "visibility": visibility,
            },
            files={
                "assetData": asset_data,
                **({"sidecarData": sidecar_data} if sidecar_data is not None else {}),
            },
            headers={
                "x-immich-checksum": str(immich_checksum) if immich_checksum is not None else None,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetMediaResponseDto,
                    parse_obj_as(
                        type_=AssetMediaResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets",
            method="PUT",
            json={
                "dateTimeOriginal": date_time_original,
                "dateTimeRelative": date_time_relative,
                "description": description,
                "duplicateId": duplicate_id,
                "ids": ids,
                "isFavorite": is_favorite,
                "latitude": latitude,
                "longitude": longitude,
                "rating": rating,
                "timeZone": time_zone,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_assets(
        self,
        *,
        ids: typing.Sequence[str],
        force: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets",
            method="DELETE",
            json={
                "force": force,
                "ids": ids,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def check_bulk_upload(
        self,
        *,
        assets: typing.Sequence[AssetBulkUploadCheckItem],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetBulkUploadCheckResponseDto]:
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
        AsyncHttpResponse[AssetBulkUploadCheckResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/bulk-upload-check",
            method="POST",
            json={
                "assets": convert_and_respect_annotation_metadata(
                    object_=assets, annotation=typing.Sequence[AssetBulkUploadCheckItem], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetBulkUploadCheckResponseDto,
                    parse_obj_as(
                        type_=AssetBulkUploadCheckResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/copy",
            method="PUT",
            json={
                "albums": albums,
                "favorite": favorite,
                "sharedLinks": shared_links,
                "sidecar": sidecar,
                "sourceId": source_id,
                "stack": stack,
                "targetId": target_id,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def run_asset_jobs(
        self,
        *,
        asset_ids: typing.Sequence[str],
        name: AssetJobName,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/jobs",
            method="POST",
            json={
                "assetIds": asset_ids,
                "name": name,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AssetMetadataBulkResponseDto]]:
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
        AsyncHttpResponse[typing.List[AssetMetadataBulkResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/metadata",
            method="PUT",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataBulkUpsertItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataBulkResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataBulkResponseDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_bulk_asset_metadata(
        self,
        *,
        items: typing.Sequence[AssetMetadataBulkDeleteItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/metadata",
            method="DELETE",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataBulkDeleteItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_statistics(
        self,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetStatsResponseDto]:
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
        AsyncHttpResponse[AssetStatsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "assets/statistics",
            method="GET",
            params={
                "isFavorite": is_favorite,
                "isTrashed": is_trashed,
                "visibility": visibility,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetStatsResponseDto,
                    parse_obj_as(
                        type_=AssetStatsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetResponseDto]:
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
        AsyncHttpResponse[AssetResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetResponseDto,
                    parse_obj_as(
                        type_=AssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[AssetResponseDto]:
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
        AsyncHttpResponse[AssetResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}",
            method="PUT",
            json={
                "dateTimeOriginal": date_time_original,
                "description": description,
                "isFavorite": is_favorite,
                "latitude": latitude,
                "livePhotoVideoId": live_photo_video_id,
                "longitude": longitude,
                "rating": rating,
                "visibility": visibility,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetResponseDto,
                    parse_obj_as(
                        type_=AssetResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AssetEditsResponseDto]:
        """
        Retrieve a series of edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AssetEditsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetEditsResponseDto,
                    parse_obj_as(
                        type_=AssetEditsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def edit_asset(
        self,
        id: str,
        *,
        edits: typing.Sequence[AssetEditActionItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetEditsResponseDto]:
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
        AsyncHttpResponse[AssetEditsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="PUT",
            json={
                "edits": convert_and_respect_annotation_metadata(
                    object_=edits, annotation=typing.Sequence[AssetEditActionItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetEditsResponseDto,
                    parse_obj_as(
                        type_=AssetEditsResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def remove_asset_edits(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Removes all edit actions (crop, rotate, mirror) associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/edits",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_metadata(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetMetadataResponseDto]]:
        """
        Retrieve all metadata key-value pairs associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetMetadataResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataResponseDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_asset_metadata(
        self,
        id: str,
        *,
        items: typing.Sequence[AssetMetadataUpsertItemDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AssetMetadataResponseDto]]:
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
        AsyncHttpResponse[typing.List[AssetMetadataResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata",
            method="PUT",
            json={
                "items": convert_and_respect_annotation_metadata(
                    object_=items, annotation=typing.Sequence[AssetMetadataUpsertItemDto], direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetMetadataResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetMetadataResponseDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_metadata_by_key(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AssetMetadataResponseDto]:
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
        AsyncHttpResponse[AssetMetadataResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata/{encode_path_param(key)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AssetMetadataResponseDto,
                    parse_obj_as(
                        type_=AssetMetadataResponseDto,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_asset_metadata(
        self, id: str, key: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/metadata/{encode_path_param(key)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_asset_ocr(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[AssetOcrResponseDto]]:
        """
        Retrieve all OCR (Optical Character Recognition) data associated with the specified asset.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AssetOcrResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/ocr",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AssetOcrResponseDto],
                    parse_obj_as(
                        type_=typing.List[AssetOcrResponseDto],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.asynccontextmanager
    async def download_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/original",
            method="GET",
            params={
                "edited": edited,
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def view_asset(
        self,
        id: str,
        *,
        edited: typing.Optional[bool] = None,
        key: typing.Optional[str] = None,
        size: typing.Optional[AssetMediaSize] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/thumbnail",
            method="GET",
            params={
                "edited": edited,
                "key": key,
                "size": size,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    @contextlib.asynccontextmanager
    async def play_asset_video(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/video/playback",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()

    async def get_main_playlist(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/main.m3u8",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def end_session(
        self,
        id: str,
        session_id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}",
            method="DELETE",
            params={
                "key": key,
                "slug": slug,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}/{encode_path_param(variant_index)}/playlist.m3u8",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            headers={
                "x-immich-hls-pos": str(immich_hls_pos) if immich_hls_pos is not None else None,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    @contextlib.asynccontextmanager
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
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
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
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            f"assets/{encode_path_param(id)}/video/stream/{encode_path_param(session_id)}/{encode_path_param(variant_index)}/{encode_path_param(filename)}",
            method="GET",
            params={
                "key": key,
                "slug": slug,
            },
            headers={
                "x-immich-hls-msn": str(immich_hls_msn) if immich_hls_msn is not None else None,
            },
            request_options=request_options,
        ) as _response:

            async def _stream() -> AsyncHttpResponse[typing.AsyncIterator[bytes]]:
                try:
                    if 200 <= _response.status_code < 300:
                        _chunk_size = request_options.get("chunk_size", None) if request_options is not None else None
                        return AsyncHttpResponse(
                            response=_response,
                            data=(_chunk async for _chunk in _response.aiter_bytes(chunk_size=_chunk_size)),
                        )
                    await _response.aread()
                    _response_json = _response.json()
                except JSONDecodeError:
                    raise ApiError(
                        status_code=_response.status_code, headers=dict(_response.headers), body=_response.text
                    )
                except ValidationError as e:
                    raise ParsingError(
                        status_code=_response.status_code,
                        headers=dict(_response.headers),
                        body=_response.json(),
                        cause=e,
                    )
                raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

            yield await _stream()
