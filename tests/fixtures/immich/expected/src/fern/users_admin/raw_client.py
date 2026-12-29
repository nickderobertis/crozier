

import datetime as dt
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
from ..types.albums_update import AlbumsUpdate
from ..types.asset_stats_response_dto import AssetStatsResponseDto
from ..types.asset_visibility import AssetVisibility
from ..types.avatar_update import AvatarUpdate
from ..types.calendar_heatmap_response_dto import CalendarHeatmapResponseDto
from ..types.calendar_heatmap_type import CalendarHeatmapType
from ..types.cast_update import CastUpdate
from ..types.download_update import DownloadUpdate
from ..types.email_notifications_update import EmailNotificationsUpdate
from ..types.folders_update import FoldersUpdate
from ..types.memories_update import MemoriesUpdate
from ..types.people_update import PeopleUpdate
from ..types.purchase_update import PurchaseUpdate
from ..types.ratings_update import RatingsUpdate
from ..types.recently_added_update import RecentlyAddedUpdate
from ..types.session_response_dto import SessionResponseDto
from ..types.shared_links_update import SharedLinksUpdate
from ..types.tags_update import TagsUpdate
from ..types.user_admin_response_dto import UserAdminResponseDto
from ..types.user_avatar_color import UserAvatarColor
from ..types.user_preferences_response_dto import UserPreferencesResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUsersAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_users_admin(
        self,
        *,
        id: typing.Optional[str] = None,
        with_deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[UserAdminResponseDto]]:
        """
        Search for users.

        Parameters
        ----------
        id : typing.Optional[str]
            User ID filter

        with_deleted : typing.Optional[bool]
            Include deleted users

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[UserAdminResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/users",
            method="GET",
            params={
                "id": id,
                "withDeleted": with_deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UserAdminResponseDto],
                    parse_obj_as(
                        type_=typing.List[UserAdminResponseDto],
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

    def create_user_admin(
        self,
        *,
        email: str,
        name: str,
        password: str,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        quota_size_in_bytes: typing.Optional[int] = OMIT,
        should_change_password: typing.Optional[bool] = OMIT,
        storage_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Create a new user.

        Parameters
        ----------
        email : str
            User email

        name : str
            User name

        password : str
            User password

        avatar_color : typing.Optional[UserAvatarColor]

        is_admin : typing.Optional[bool]
            Grant admin privileges

        notify : typing.Optional[bool]
            Send notification email

        pin_code : typing.Optional[str]
            PIN code

        quota_size_in_bytes : typing.Optional[int]
            Storage quota in bytes

        should_change_password : typing.Optional[bool]
            Require password change on next login

        storage_label : typing.Optional[str]
            Storage label

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "admin/users",
            method="POST",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "isAdmin": is_admin,
                "name": name,
                "notify": notify,
                "password": password,
                "pinCode": pin_code,
                "quotaSizeInBytes": quota_size_in_bytes,
                "shouldChangePassword": should_change_password,
                "storageLabel": storage_label,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    def get_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Retrieve  a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    def update_user_admin(
        self,
        id: str,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        quota_size_in_bytes: typing.Optional[int] = OMIT,
        should_change_password: typing.Optional[bool] = OMIT,
        storage_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Update an existing user.

        Parameters
        ----------
        id : str

        avatar_color : typing.Optional[UserAvatarColor]

        email : typing.Optional[str]
            User email

        is_admin : typing.Optional[bool]
            Grant admin privileges

        name : typing.Optional[str]
            User name

        password : typing.Optional[str]
            User password

        pin_code : typing.Optional[str]
            PIN code

        quota_size_in_bytes : typing.Optional[int]
            Storage quota in bytes

        should_change_password : typing.Optional[bool]
            Require password change on next login

        storage_label : typing.Optional[str]
            Storage label

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="PUT",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "isAdmin": is_admin,
                "name": name,
                "password": password,
                "pinCode": pin_code,
                "quotaSizeInBytes": quota_size_in_bytes,
                "shouldChangePassword": should_change_password,
                "storageLabel": storage_label,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    def delete_user_admin(
        self, id: str, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Delete a user.

        Parameters
        ----------
        id : str

        force : typing.Optional[bool]
            Force delete even if user has assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="DELETE",
            json={
                "force": force,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    def get_user_calendar_heatmap_admin(
        self,
        id: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        type: typing.Optional[CalendarHeatmapType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CalendarHeatmapResponseDto]:
        """
        Retrieve activity counts for a specified period, in a calendar heatmap format.

        Parameters
        ----------
        id : str

        from_ : typing.Optional[dt.date]
            Start date in UTC

        to : typing.Optional[dt.date]
            End date in UTC

        type : typing.Optional[CalendarHeatmapType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CalendarHeatmapResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/calendar-heatmap",
            method="GET",
            params={
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CalendarHeatmapResponseDto,
                    parse_obj_as(
                        type_=CalendarHeatmapResponseDto,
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

    def get_user_preferences_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserPreferencesResponseDto]:
        """
        Retrieve the preferences of a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserPreferencesResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/preferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserPreferencesResponseDto,
                    parse_obj_as(
                        type_=UserPreferencesResponseDto,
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

    def update_user_preferences_admin(
        self,
        id: str,
        *,
        albums: typing.Optional[AlbumsUpdate] = OMIT,
        avatar: typing.Optional[AvatarUpdate] = OMIT,
        cast: typing.Optional[CastUpdate] = OMIT,
        download: typing.Optional[DownloadUpdate] = OMIT,
        email_notifications: typing.Optional[EmailNotificationsUpdate] = OMIT,
        folders: typing.Optional[FoldersUpdate] = OMIT,
        memories: typing.Optional[MemoriesUpdate] = OMIT,
        people: typing.Optional[PeopleUpdate] = OMIT,
        purchase: typing.Optional[PurchaseUpdate] = OMIT,
        ratings: typing.Optional[RatingsUpdate] = OMIT,
        recently_added: typing.Optional[RecentlyAddedUpdate] = OMIT,
        shared_links: typing.Optional[SharedLinksUpdate] = OMIT,
        tags: typing.Optional[TagsUpdate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserPreferencesResponseDto]:
        """
        Update the preferences of a specific user.

        Parameters
        ----------
        id : str

        albums : typing.Optional[AlbumsUpdate]

        avatar : typing.Optional[AvatarUpdate]

        cast : typing.Optional[CastUpdate]

        download : typing.Optional[DownloadUpdate]

        email_notifications : typing.Optional[EmailNotificationsUpdate]

        folders : typing.Optional[FoldersUpdate]

        memories : typing.Optional[MemoriesUpdate]

        people : typing.Optional[PeopleUpdate]

        purchase : typing.Optional[PurchaseUpdate]

        ratings : typing.Optional[RatingsUpdate]

        recently_added : typing.Optional[RecentlyAddedUpdate]

        shared_links : typing.Optional[SharedLinksUpdate]

        tags : typing.Optional[TagsUpdate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserPreferencesResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/preferences",
            method="PUT",
            json={
                "albums": convert_and_respect_annotation_metadata(
                    object_=albums, annotation=AlbumsUpdate, direction="write"
                ),
                "avatar": convert_and_respect_annotation_metadata(
                    object_=avatar, annotation=AvatarUpdate, direction="write"
                ),
                "cast": convert_and_respect_annotation_metadata(object_=cast, annotation=CastUpdate, direction="write"),
                "download": convert_and_respect_annotation_metadata(
                    object_=download, annotation=DownloadUpdate, direction="write"
                ),
                "emailNotifications": convert_and_respect_annotation_metadata(
                    object_=email_notifications, annotation=EmailNotificationsUpdate, direction="write"
                ),
                "folders": convert_and_respect_annotation_metadata(
                    object_=folders, annotation=FoldersUpdate, direction="write"
                ),
                "memories": convert_and_respect_annotation_metadata(
                    object_=memories, annotation=MemoriesUpdate, direction="write"
                ),
                "people": convert_and_respect_annotation_metadata(
                    object_=people, annotation=PeopleUpdate, direction="write"
                ),
                "purchase": convert_and_respect_annotation_metadata(
                    object_=purchase, annotation=PurchaseUpdate, direction="write"
                ),
                "ratings": convert_and_respect_annotation_metadata(
                    object_=ratings, annotation=RatingsUpdate, direction="write"
                ),
                "recentlyAdded": convert_and_respect_annotation_metadata(
                    object_=recently_added, annotation=RecentlyAddedUpdate, direction="write"
                ),
                "sharedLinks": convert_and_respect_annotation_metadata(
                    object_=shared_links, annotation=SharedLinksUpdate, direction="write"
                ),
                "tags": convert_and_respect_annotation_metadata(object_=tags, annotation=TagsUpdate, direction="write"),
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
                    UserPreferencesResponseDto,
                    parse_obj_as(
                        type_=UserPreferencesResponseDto,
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

    def restore_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Restore a previously deleted user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    def get_user_sessions_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[SessionResponseDto]]:
        """
        Retrieve all sessions for a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[SessionResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionResponseDto],
                    parse_obj_as(
                        type_=typing.List[SessionResponseDto],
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

    def get_user_statistics_admin(
        self,
        id: str,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[AssetStatsResponseDto]:
        """
        Retrieve asset statistics for a specific user.

        Parameters
        ----------
        id : str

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
            f"admin/users/{encode_path_param(id)}/statistics",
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


class AsyncRawUsersAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_users_admin(
        self,
        *,
        id: typing.Optional[str] = None,
        with_deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[UserAdminResponseDto]]:
        """
        Search for users.

        Parameters
        ----------
        id : typing.Optional[str]
            User ID filter

        with_deleted : typing.Optional[bool]
            Include deleted users

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[UserAdminResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/users",
            method="GET",
            params={
                "id": id,
                "withDeleted": with_deleted,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UserAdminResponseDto],
                    parse_obj_as(
                        type_=typing.List[UserAdminResponseDto],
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

    async def create_user_admin(
        self,
        *,
        email: str,
        name: str,
        password: str,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        notify: typing.Optional[bool] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        quota_size_in_bytes: typing.Optional[int] = OMIT,
        should_change_password: typing.Optional[bool] = OMIT,
        storage_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Create a new user.

        Parameters
        ----------
        email : str
            User email

        name : str
            User name

        password : str
            User password

        avatar_color : typing.Optional[UserAvatarColor]

        is_admin : typing.Optional[bool]
            Grant admin privileges

        notify : typing.Optional[bool]
            Send notification email

        pin_code : typing.Optional[str]
            PIN code

        quota_size_in_bytes : typing.Optional[int]
            Storage quota in bytes

        should_change_password : typing.Optional[bool]
            Require password change on next login

        storage_label : typing.Optional[str]
            Storage label

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "admin/users",
            method="POST",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "isAdmin": is_admin,
                "name": name,
                "notify": notify,
                "password": password,
                "pinCode": pin_code,
                "quotaSizeInBytes": quota_size_in_bytes,
                "shouldChangePassword": should_change_password,
                "storageLabel": storage_label,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    async def get_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Retrieve  a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    async def update_user_admin(
        self,
        id: str,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        is_admin: typing.Optional[bool] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        pin_code: typing.Optional[str] = OMIT,
        quota_size_in_bytes: typing.Optional[int] = OMIT,
        should_change_password: typing.Optional[bool] = OMIT,
        storage_label: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Update an existing user.

        Parameters
        ----------
        id : str

        avatar_color : typing.Optional[UserAvatarColor]

        email : typing.Optional[str]
            User email

        is_admin : typing.Optional[bool]
            Grant admin privileges

        name : typing.Optional[str]
            User name

        password : typing.Optional[str]
            User password

        pin_code : typing.Optional[str]
            PIN code

        quota_size_in_bytes : typing.Optional[int]
            Storage quota in bytes

        should_change_password : typing.Optional[bool]
            Require password change on next login

        storage_label : typing.Optional[str]
            Storage label

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="PUT",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "isAdmin": is_admin,
                "name": name,
                "password": password,
                "pinCode": pin_code,
                "quotaSizeInBytes": quota_size_in_bytes,
                "shouldChangePassword": should_change_password,
                "storageLabel": storage_label,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    async def delete_user_admin(
        self, id: str, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Delete a user.

        Parameters
        ----------
        id : str

        force : typing.Optional[bool]
            Force delete even if user has assets

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}",
            method="DELETE",
            json={
                "force": force,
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
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    async def get_user_calendar_heatmap_admin(
        self,
        id: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        type: typing.Optional[CalendarHeatmapType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CalendarHeatmapResponseDto]:
        """
        Retrieve activity counts for a specified period, in a calendar heatmap format.

        Parameters
        ----------
        id : str

        from_ : typing.Optional[dt.date]
            Start date in UTC

        to : typing.Optional[dt.date]
            End date in UTC

        type : typing.Optional[CalendarHeatmapType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CalendarHeatmapResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/calendar-heatmap",
            method="GET",
            params={
                "from": str(from_) if from_ is not None else None,
                "to": str(to) if to is not None else None,
                "type": type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CalendarHeatmapResponseDto,
                    parse_obj_as(
                        type_=CalendarHeatmapResponseDto,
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

    async def get_user_preferences_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserPreferencesResponseDto]:
        """
        Retrieve the preferences of a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserPreferencesResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/preferences",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserPreferencesResponseDto,
                    parse_obj_as(
                        type_=UserPreferencesResponseDto,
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

    async def update_user_preferences_admin(
        self,
        id: str,
        *,
        albums: typing.Optional[AlbumsUpdate] = OMIT,
        avatar: typing.Optional[AvatarUpdate] = OMIT,
        cast: typing.Optional[CastUpdate] = OMIT,
        download: typing.Optional[DownloadUpdate] = OMIT,
        email_notifications: typing.Optional[EmailNotificationsUpdate] = OMIT,
        folders: typing.Optional[FoldersUpdate] = OMIT,
        memories: typing.Optional[MemoriesUpdate] = OMIT,
        people: typing.Optional[PeopleUpdate] = OMIT,
        purchase: typing.Optional[PurchaseUpdate] = OMIT,
        ratings: typing.Optional[RatingsUpdate] = OMIT,
        recently_added: typing.Optional[RecentlyAddedUpdate] = OMIT,
        shared_links: typing.Optional[SharedLinksUpdate] = OMIT,
        tags: typing.Optional[TagsUpdate] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserPreferencesResponseDto]:
        """
        Update the preferences of a specific user.

        Parameters
        ----------
        id : str

        albums : typing.Optional[AlbumsUpdate]

        avatar : typing.Optional[AvatarUpdate]

        cast : typing.Optional[CastUpdate]

        download : typing.Optional[DownloadUpdate]

        email_notifications : typing.Optional[EmailNotificationsUpdate]

        folders : typing.Optional[FoldersUpdate]

        memories : typing.Optional[MemoriesUpdate]

        people : typing.Optional[PeopleUpdate]

        purchase : typing.Optional[PurchaseUpdate]

        ratings : typing.Optional[RatingsUpdate]

        recently_added : typing.Optional[RecentlyAddedUpdate]

        shared_links : typing.Optional[SharedLinksUpdate]

        tags : typing.Optional[TagsUpdate]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserPreferencesResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/preferences",
            method="PUT",
            json={
                "albums": convert_and_respect_annotation_metadata(
                    object_=albums, annotation=AlbumsUpdate, direction="write"
                ),
                "avatar": convert_and_respect_annotation_metadata(
                    object_=avatar, annotation=AvatarUpdate, direction="write"
                ),
                "cast": convert_and_respect_annotation_metadata(object_=cast, annotation=CastUpdate, direction="write"),
                "download": convert_and_respect_annotation_metadata(
                    object_=download, annotation=DownloadUpdate, direction="write"
                ),
                "emailNotifications": convert_and_respect_annotation_metadata(
                    object_=email_notifications, annotation=EmailNotificationsUpdate, direction="write"
                ),
                "folders": convert_and_respect_annotation_metadata(
                    object_=folders, annotation=FoldersUpdate, direction="write"
                ),
                "memories": convert_and_respect_annotation_metadata(
                    object_=memories, annotation=MemoriesUpdate, direction="write"
                ),
                "people": convert_and_respect_annotation_metadata(
                    object_=people, annotation=PeopleUpdate, direction="write"
                ),
                "purchase": convert_and_respect_annotation_metadata(
                    object_=purchase, annotation=PurchaseUpdate, direction="write"
                ),
                "ratings": convert_and_respect_annotation_metadata(
                    object_=ratings, annotation=RatingsUpdate, direction="write"
                ),
                "recentlyAdded": convert_and_respect_annotation_metadata(
                    object_=recently_added, annotation=RecentlyAddedUpdate, direction="write"
                ),
                "sharedLinks": convert_and_respect_annotation_metadata(
                    object_=shared_links, annotation=SharedLinksUpdate, direction="write"
                ),
                "tags": convert_and_respect_annotation_metadata(object_=tags, annotation=TagsUpdate, direction="write"),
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
                    UserPreferencesResponseDto,
                    parse_obj_as(
                        type_=UserPreferencesResponseDto,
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

    async def restore_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Restore a previously deleted user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/restore",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserAdminResponseDto,
                    parse_obj_as(
                        type_=UserAdminResponseDto,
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

    async def get_user_sessions_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[SessionResponseDto]]:
        """
        Retrieve all sessions for a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[SessionResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"admin/users/{encode_path_param(id)}/sessions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[SessionResponseDto],
                    parse_obj_as(
                        type_=typing.List[SessionResponseDto],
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

    async def get_user_statistics_admin(
        self,
        id: str,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[AssetStatsResponseDto]:
        """
        Retrieve asset statistics for a specific user.

        Parameters
        ----------
        id : str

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
            f"admin/users/{encode_path_param(id)}/statistics",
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
