

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.album_response_dto import AlbumResponseDto
from ..types.album_statistics_response_dto import AlbumStatisticsResponseDto
from ..types.album_user_add_dto import AlbumUserAddDto
from ..types.album_user_create_dto import AlbumUserCreateDto
from ..types.album_user_role import AlbumUserRole
from ..types.albums_add_assets_response_dto import AlbumsAddAssetsResponseDto
from ..types.asset_order import AssetOrder
from ..types.bulk_id_response_dto import BulkIdResponseDto
from ..types.map_marker_response_dto import MapMarkerResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawAlbumsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_albums(
        self,
        *,
        asset_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        is_owned: typing.Optional[bool] = None,
        is_shared: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[AlbumResponseDto]]:
        """
        Retrieve a list of albums available to the authenticated user.

        Parameters
        ----------
        asset_id : typing.Optional[str]
            Filter albums containing this asset ID (ignores other parameters)

        id : typing.Optional[str]
            Album ID

        is_owned : typing.Optional[bool]
            Filter by ownership: true = only owned, false = only shared-with-me, undefined = no filter

        is_shared : typing.Optional[bool]
            Filter by shared status: true = only shared, false = not shared, undefined = no filter

        name : typing.Optional[str]
            Album name (exact match)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[AlbumResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "albums",
            method="GET",
            params={
                "assetId": asset_id,
                "id": id,
                "isOwned": is_owned,
                "isShared": is_shared,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlbumResponseDto],
                    parse_obj_as(
                        type_=typing.List[AlbumResponseDto],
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

    def create_album(
        self,
        *,
        album_name: str,
        album_users: typing.Optional[typing.Sequence[AlbumUserCreateDto]] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumResponseDto]:
        """
        Create a new album. The album can also be created with initial users and assets.

        Parameters
        ----------
        album_name : str
            Album name

        album_users : typing.Optional[typing.Sequence[AlbumUserCreateDto]]
            Album users

        asset_ids : typing.Optional[typing.Sequence[str]]
            Initial asset IDs

        description : typing.Optional[str]
            Album description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "albums",
            method="POST",
            json={
                "albumName": album_name,
                "albumUsers": convert_and_respect_annotation_metadata(
                    object_=album_users, annotation=typing.Sequence[AlbumUserCreateDto], direction="write"
                ),
                "assetIds": asset_ids,
                "description": description,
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    def add_assets_to_albums(
        self,
        *,
        album_ids: typing.Sequence[str],
        asset_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumsAddAssetsResponseDto]:
        """
        Send a list of asset IDs and album IDs to add each asset to each album.

        Parameters
        ----------
        album_ids : typing.Sequence[str]
            Album IDs

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumsAddAssetsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "albums/assets",
            method="PUT",
            json={
                "albumIds": album_ids,
                "assetIds": asset_ids,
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
                    AlbumsAddAssetsResponseDto,
                    parse_obj_as(
                        type_=AlbumsAddAssetsResponseDto,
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

    def get_album_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[AlbumStatisticsResponseDto]:
        """
        Returns statistics about the albums available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumStatisticsResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "albums/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumStatisticsResponseDto,
                    parse_obj_as(
                        type_=AlbumStatisticsResponseDto,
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

    def get_album_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumResponseDto]:
        """
        Retrieve information about a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}",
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    def delete_album(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete a specific album by its ID. Note the album is initially trashed and then immediately scheduled for deletion, but relies on a background job to complete the process.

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
            f"albums/{encode_path_param(id)}",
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

    def update_album_info(
        self,
        id: str,
        *,
        album_name: typing.Optional[str] = OMIT,
        album_thumbnail_asset_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activity_enabled: typing.Optional[bool] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumResponseDto]:
        """
        Update the information of a specific album by its ID. This endpoint can be used to update the album name, description, sort order, etc. However, it is not used to add or remove assets or users from the album.

        Parameters
        ----------
        id : str

        album_name : typing.Optional[str]
            Album name

        album_thumbnail_asset_id : typing.Optional[str]
            Album thumbnail asset ID

        description : typing.Optional[str]
            Album description

        is_activity_enabled : typing.Optional[bool]
            Enable activity feed

        order : typing.Optional[AssetOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}",
            method="PATCH",
            json={
                "albumName": album_name,
                "albumThumbnailAssetId": album_thumbnail_asset_id,
                "description": description,
                "isActivityEnabled": is_activity_enabled,
                "order": order,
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    def add_assets_to_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Add multiple assets to a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/assets",
            method="PUT",
            json={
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
                _data = typing.cast(
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    def remove_asset_from_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Remove multiple assets from a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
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
                _data = typing.cast(
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    def get_album_map_markers(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[MapMarkerResponseDto]]:
        """
        Retrieve map marker information for a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[MapMarkerResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/map-markers",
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
                    typing.List[MapMarkerResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapMarkerResponseDto],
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

    def update_album_user(
        self, id: str, user_id: str, *, role: AlbumUserRole, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Change the role for a specific user in a specific album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        role : AlbumUserRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/user/{encode_path_param(user_id)}",
            method="PUT",
            json={
                "role": role,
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

    def remove_user_from_album(
        self, id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Remove a user from an album. Use an ID of "me" to leave a shared album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/user/{encode_path_param(user_id)}",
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

    def add_users_to_album(
        self,
        id: str,
        *,
        album_users: typing.Sequence[AlbumUserAddDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AlbumResponseDto]:
        """
        Share an album with multiple users. Each user can be given a specific role in the album.

        Parameters
        ----------
        id : str

        album_users : typing.Sequence[AlbumUserAddDto]
            Album users to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[AlbumResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/users",
            method="PUT",
            json={
                "albumUsers": convert_and_respect_annotation_metadata(
                    object_=album_users, annotation=typing.Sequence[AlbumUserAddDto], direction="write"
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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


class AsyncRawAlbumsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_albums(
        self,
        *,
        asset_id: typing.Optional[str] = None,
        id: typing.Optional[str] = None,
        is_owned: typing.Optional[bool] = None,
        is_shared: typing.Optional[bool] = None,
        name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[AlbumResponseDto]]:
        """
        Retrieve a list of albums available to the authenticated user.

        Parameters
        ----------
        asset_id : typing.Optional[str]
            Filter albums containing this asset ID (ignores other parameters)

        id : typing.Optional[str]
            Album ID

        is_owned : typing.Optional[bool]
            Filter by ownership: true = only owned, false = only shared-with-me, undefined = no filter

        is_shared : typing.Optional[bool]
            Filter by shared status: true = only shared, false = not shared, undefined = no filter

        name : typing.Optional[str]
            Album name (exact match)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[AlbumResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "albums",
            method="GET",
            params={
                "assetId": asset_id,
                "id": id,
                "isOwned": is_owned,
                "isShared": is_shared,
                "name": name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[AlbumResponseDto],
                    parse_obj_as(
                        type_=typing.List[AlbumResponseDto],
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

    async def create_album(
        self,
        *,
        album_name: str,
        album_users: typing.Optional[typing.Sequence[AlbumUserCreateDto]] = OMIT,
        asset_ids: typing.Optional[typing.Sequence[str]] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumResponseDto]:
        """
        Create a new album. The album can also be created with initial users and assets.

        Parameters
        ----------
        album_name : str
            Album name

        album_users : typing.Optional[typing.Sequence[AlbumUserCreateDto]]
            Album users

        asset_ids : typing.Optional[typing.Sequence[str]]
            Initial asset IDs

        description : typing.Optional[str]
            Album description

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "albums",
            method="POST",
            json={
                "albumName": album_name,
                "albumUsers": convert_and_respect_annotation_metadata(
                    object_=album_users, annotation=typing.Sequence[AlbumUserCreateDto], direction="write"
                ),
                "assetIds": asset_ids,
                "description": description,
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    async def add_assets_to_albums(
        self,
        *,
        album_ids: typing.Sequence[str],
        asset_ids: typing.Sequence[str],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumsAddAssetsResponseDto]:
        """
        Send a list of asset IDs and album IDs to add each asset to each album.

        Parameters
        ----------
        album_ids : typing.Sequence[str]
            Album IDs

        asset_ids : typing.Sequence[str]
            Asset IDs

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumsAddAssetsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "albums/assets",
            method="PUT",
            json={
                "albumIds": album_ids,
                "assetIds": asset_ids,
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
                    AlbumsAddAssetsResponseDto,
                    parse_obj_as(
                        type_=AlbumsAddAssetsResponseDto,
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

    async def get_album_statistics(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[AlbumStatisticsResponseDto]:
        """
        Returns statistics about the albums available to the authenticated user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumStatisticsResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "albums/statistics",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    AlbumStatisticsResponseDto,
                    parse_obj_as(
                        type_=AlbumStatisticsResponseDto,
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

    async def get_album_info(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumResponseDto]:
        """
        Retrieve information about a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}",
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    async def delete_album(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete a specific album by its ID. Note the album is initially trashed and then immediately scheduled for deletion, but relies on a background job to complete the process.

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
            f"albums/{encode_path_param(id)}",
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

    async def update_album_info(
        self,
        id: str,
        *,
        album_name: typing.Optional[str] = OMIT,
        album_thumbnail_asset_id: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        is_activity_enabled: typing.Optional[bool] = OMIT,
        order: typing.Optional[AssetOrder] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumResponseDto]:
        """
        Update the information of a specific album by its ID. This endpoint can be used to update the album name, description, sort order, etc. However, it is not used to add or remove assets or users from the album.

        Parameters
        ----------
        id : str

        album_name : typing.Optional[str]
            Album name

        album_thumbnail_asset_id : typing.Optional[str]
            Album thumbnail asset ID

        description : typing.Optional[str]
            Album description

        is_activity_enabled : typing.Optional[bool]
            Enable activity feed

        order : typing.Optional[AssetOrder]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}",
            method="PATCH",
            json={
                "albumName": album_name,
                "albumThumbnailAssetId": album_thumbnail_asset_id,
                "description": description,
                "isActivityEnabled": is_activity_enabled,
                "order": order,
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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

    async def add_assets_to_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Add multiple assets to a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/assets",
            method="PUT",
            json={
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
                _data = typing.cast(
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    async def remove_asset_from_album(
        self, id: str, *, ids: typing.Sequence[str], request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[BulkIdResponseDto]]:
        """
        Remove multiple assets from a specific album by its ID.

        Parameters
        ----------
        id : str

        ids : typing.Sequence[str]
            IDs to process

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[BulkIdResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/assets",
            method="DELETE",
            json={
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
                _data = typing.cast(
                    typing.List[BulkIdResponseDto],
                    parse_obj_as(
                        type_=typing.List[BulkIdResponseDto],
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

    async def get_album_map_markers(
        self,
        id: str,
        *,
        key: typing.Optional[str] = None,
        slug: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[MapMarkerResponseDto]]:
        """
        Retrieve map marker information for a specific album by its ID.

        Parameters
        ----------
        id : str

        key : typing.Optional[str]

        slug : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[MapMarkerResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/map-markers",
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
                    typing.List[MapMarkerResponseDto],
                    parse_obj_as(
                        type_=typing.List[MapMarkerResponseDto],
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

    async def update_album_user(
        self, id: str, user_id: str, *, role: AlbumUserRole, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Change the role for a specific user in a specific album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        role : AlbumUserRole

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/user/{encode_path_param(user_id)}",
            method="PUT",
            json={
                "role": role,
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

    async def remove_user_from_album(
        self, id: str, user_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Remove a user from an album. Use an ID of "me" to leave a shared album.

        Parameters
        ----------
        id : str
            Album ID

        user_id : str
            Album user ID, or "me" to reference the current user.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/user/{encode_path_param(user_id)}",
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

    async def add_users_to_album(
        self,
        id: str,
        *,
        album_users: typing.Sequence[AlbumUserAddDto],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AlbumResponseDto]:
        """
        Share an album with multiple users. Each user can be given a specific role in the album.

        Parameters
        ----------
        id : str

        album_users : typing.Sequence[AlbumUserAddDto]
            Album users to add

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[AlbumResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"albums/{encode_path_param(id)}/users",
            method="PUT",
            json={
                "albumUsers": convert_and_respect_annotation_metadata(
                    object_=album_users, annotation=typing.Sequence[AlbumUserAddDto], direction="write"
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
                    AlbumResponseDto,
                    parse_obj_as(
                        type_=AlbumResponseDto,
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
