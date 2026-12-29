

import contextlib
import datetime as dt
import typing
from json.decoder import JSONDecodeError

from .. import core
from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.albums_update import AlbumsUpdate
from ..types.avatar_update import AvatarUpdate
from ..types.calendar_heatmap_response_dto import CalendarHeatmapResponseDto
from ..types.calendar_heatmap_type import CalendarHeatmapType
from ..types.cast_update import CastUpdate
from ..types.create_profile_image_response_dto import CreateProfileImageResponseDto
from ..types.download_update import DownloadUpdate
from ..types.email_notifications_update import EmailNotificationsUpdate
from ..types.folders_update import FoldersUpdate
from ..types.license_response_dto import LicenseResponseDto
from ..types.memories_update import MemoriesUpdate
from ..types.onboarding_response_dto import OnboardingResponseDto
from ..types.people_update import PeopleUpdate
from ..types.purchase_update import PurchaseUpdate
from ..types.ratings_update import RatingsUpdate
from ..types.recently_added_update import RecentlyAddedUpdate
from ..types.shared_links_update import SharedLinksUpdate
from ..types.tags_update import TagsUpdate
from ..types.user_admin_response_dto import UserAdminResponseDto
from ..types.user_avatar_color import UserAvatarColor
from ..types.user_preferences_response_dto import UserPreferencesResponseDto
from ..types.user_response_dto import UserResponseDto
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawUsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def search_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[UserResponseDto]]:
        """
        Retrieve a list of all users on the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[UserResponseDto]]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UserResponseDto],
                    parse_obj_as(
                        type_=typing.List[UserResponseDto],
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

    def get_my_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Retrieve information about the user making the API request.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me",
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

    def update_my_user(
        self,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[UserAdminResponseDto]:
        """
        Update the current user making the API request.

        Parameters
        ----------
        avatar_color : typing.Optional[UserAvatarColor]

        email : typing.Optional[str]
            User email

        name : typing.Optional[str]
            User name

        password : typing.Optional[str]
            User password (deprecated, use change password endpoint)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserAdminResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me",
            method="PUT",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "name": name,
                "password": password,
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

    def get_my_calendar_heatmap(
        self,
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
            "users/me/calendar-heatmap",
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

    def get_user_license(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LicenseResponseDto]:
        """
        Retrieve information about whether the current user has a registered product key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LicenseResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/license",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LicenseResponseDto,
                    parse_obj_as(
                        type_=LicenseResponseDto,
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

    def set_user_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LicenseResponseDto]:
        """
        Register a product key for the current user.

        Parameters
        ----------
        activation_key : str
            Activation key

        license_key : str
            License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LicenseResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/license",
            method="PUT",
            json={
                "activationKey": activation_key,
                "licenseKey": license_key,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LicenseResponseDto,
                    parse_obj_as(
                        type_=LicenseResponseDto,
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

    def delete_user_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete the registered product key for the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/license",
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

    def get_user_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OnboardingResponseDto]:
        """
        Retrieve the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OnboardingResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OnboardingResponseDto,
                    parse_obj_as(
                        type_=OnboardingResponseDto,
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

    def set_user_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[OnboardingResponseDto]:
        """
        Update the onboarding status of the current user.

        Parameters
        ----------
        is_onboarded : bool
            Is user onboarded

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[OnboardingResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
            method="PUT",
            json={
                "isOnboarded": is_onboarded,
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
                    OnboardingResponseDto,
                    parse_obj_as(
                        type_=OnboardingResponseDto,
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

    def delete_user_onboarding(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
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

    def get_my_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserPreferencesResponseDto]:
        """
        Retrieve the preferences for the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserPreferencesResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/me/preferences",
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

    def update_my_preferences(
        self,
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
        Update the preferences of the current user.

        Parameters
        ----------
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
            "users/me/preferences",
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

    def create_profile_image(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CreateProfileImageResponseDto]:
        """
        Upload and set a new profile image for the current user.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CreateProfileImageResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            "users/profile-image",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateProfileImageResponseDto,
                    parse_obj_as(
                        type_=CreateProfileImageResponseDto,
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

    def delete_profile_image(self, *, request_options: typing.Optional[RequestOptions] = None) -> HttpResponse[None]:
        """
        Delete the profile image of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "users/profile-image",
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

    def get_user(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[UserResponseDto]:
        """
        Retrieve a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[UserResponseDto]

        """
        _response = self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponseDto,
                    parse_obj_as(
                        type_=UserResponseDto,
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
    def get_profile_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[HttpResponse[typing.Iterator[bytes]]]:
        """
        Retrieve the profile image file for a user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[HttpResponse[typing.Iterator[bytes]]]

        """
        with self._client_wrapper.httpx_client.stream(
            f"users/{encode_path_param(id)}/profile-image",
            method="GET",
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


class AsyncRawUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def search_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[UserResponseDto]]:
        """
        Retrieve a list of all users on the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[UserResponseDto]]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[UserResponseDto],
                    parse_obj_as(
                        type_=typing.List[UserResponseDto],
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

    async def get_my_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Retrieve information about the user making the API request.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me",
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

    async def update_my_user(
        self,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[UserAdminResponseDto]:
        """
        Update the current user making the API request.

        Parameters
        ----------
        avatar_color : typing.Optional[UserAvatarColor]

        email : typing.Optional[str]
            User email

        name : typing.Optional[str]
            User name

        password : typing.Optional[str]
            User password (deprecated, use change password endpoint)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserAdminResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me",
            method="PUT",
            json={
                "avatarColor": avatar_color,
                "email": email,
                "name": name,
                "password": password,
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

    async def get_my_calendar_heatmap(
        self,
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
            "users/me/calendar-heatmap",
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

    async def get_user_license(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LicenseResponseDto]:
        """
        Retrieve information about whether the current user has a registered product key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LicenseResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/license",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LicenseResponseDto,
                    parse_obj_as(
                        type_=LicenseResponseDto,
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

    async def set_user_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LicenseResponseDto]:
        """
        Register a product key for the current user.

        Parameters
        ----------
        activation_key : str
            Activation key

        license_key : str
            License key (format: /^IM(SV|CL)(-[\\dA-Za-z]{4}){8}$/)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LicenseResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/license",
            method="PUT",
            json={
                "activationKey": activation_key,
                "licenseKey": license_key,
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LicenseResponseDto,
                    parse_obj_as(
                        type_=LicenseResponseDto,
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

    async def delete_user_license(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete the registered product key for the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/license",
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

    async def get_user_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OnboardingResponseDto]:
        """
        Retrieve the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OnboardingResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    OnboardingResponseDto,
                    parse_obj_as(
                        type_=OnboardingResponseDto,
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

    async def set_user_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[OnboardingResponseDto]:
        """
        Update the onboarding status of the current user.

        Parameters
        ----------
        is_onboarded : bool
            Is user onboarded

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[OnboardingResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
            method="PUT",
            json={
                "isOnboarded": is_onboarded,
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
                    OnboardingResponseDto,
                    parse_obj_as(
                        type_=OnboardingResponseDto,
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

    async def delete_user_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/onboarding",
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

    async def get_my_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserPreferencesResponseDto]:
        """
        Retrieve the preferences for the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserPreferencesResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/me/preferences",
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

    async def update_my_preferences(
        self,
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
        Update the preferences of the current user.

        Parameters
        ----------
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
            "users/me/preferences",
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

    async def create_profile_image(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CreateProfileImageResponseDto]:
        """
        Upload and set a new profile image for the current user.

        Parameters
        ----------
        file : core.File
            See core.File for more documentation

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CreateProfileImageResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/profile-image",
            method="POST",
            data={},
            files={
                "file": file,
            },
            request_options=request_options,
            omit=OMIT,
            force_multipart=True,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateProfileImageResponseDto,
                    parse_obj_as(
                        type_=CreateProfileImageResponseDto,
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

    async def delete_profile_image(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Delete the profile image of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "users/profile-image",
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

    async def get_user(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[UserResponseDto]:
        """
        Retrieve a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[UserResponseDto]

        """
        _response = await self._client_wrapper.httpx_client.request(
            f"users/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    UserResponseDto,
                    parse_obj_as(
                        type_=UserResponseDto,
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
    async def get_profile_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]:
        """
        Retrieve the profile image file for a user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[AsyncHttpResponse[typing.AsyncIterator[bytes]]]

        """
        async with self._client_wrapper.httpx_client.stream(
            f"users/{encode_path_param(id)}/profile-image",
            method="GET",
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
