

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawUsersAdminClient, RawUsersAdminClient


OMIT = typing.cast(typing.Any, ...)


class UsersAdminClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersAdminClient
        """
        return self._raw_client

    def search_users_admin(
        self,
        *,
        id: typing.Optional[str] = None,
        with_deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserAdminResponseDto]:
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
        typing.List[UserAdminResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.search_users_admin()
        """
        _response = self._raw_client.search_users_admin(
            id=id, with_deleted=with_deleted, request_options=request_options
        )
        return _response.data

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
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.create_user_admin(
            email="email",
            name="name",
            password="password",
        )
        """
        _response = self._raw_client.create_user_admin(
            email=email,
            name=name,
            password=password,
            avatar_color=avatar_color,
            is_admin=is_admin,
            notify=notify,
            pin_code=pin_code,
            quota_size_in_bytes=quota_size_in_bytes,
            should_change_password=should_change_password,
            storage_label=storage_label,
            request_options=request_options,
        )
        return _response.data

    def get_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Retrieve  a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.get_user_admin(
            id="id",
        )
        """
        _response = self._raw_client.get_user_admin(id, request_options=request_options)
        return _response.data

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
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.update_user_admin(
            id="id",
        )
        """
        _response = self._raw_client.update_user_admin(
            id,
            avatar_color=avatar_color,
            email=email,
            is_admin=is_admin,
            name=name,
            password=password,
            pin_code=pin_code,
            quota_size_in_bytes=quota_size_in_bytes,
            should_change_password=should_change_password,
            storage_label=storage_label,
            request_options=request_options,
        )
        return _response.data

    def delete_user_admin(
        self, id: str, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.delete_user_admin(
            id="id",
        )
        """
        _response = self._raw_client.delete_user_admin(id, force=force, request_options=request_options)
        return _response.data

    def get_user_calendar_heatmap_admin(
        self,
        id: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        type: typing.Optional[CalendarHeatmapType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalendarHeatmapResponseDto:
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
        CalendarHeatmapResponseDto


        Examples
        --------
        import datetime

        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.get_user_calendar_heatmap_admin(
            id="id",
            from_=datetime.date.fromisoformat(
                "2024-01-01",
            ),
            to=datetime.date.fromisoformat(
                "2024-01-01",
            ),
        )
        """
        _response = self._raw_client.get_user_calendar_heatmap_admin(
            id, from_=from_, to=to, type=type, request_options=request_options
        )
        return _response.data

    def get_user_preferences_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserPreferencesResponseDto:
        """
        Retrieve the preferences of a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPreferencesResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.get_user_preferences_admin(
            id="id",
        )
        """
        _response = self._raw_client.get_user_preferences_admin(id, request_options=request_options)
        return _response.data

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
    ) -> UserPreferencesResponseDto:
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
        UserPreferencesResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.update_user_preferences_admin(
            id="id",
        )
        """
        _response = self._raw_client.update_user_preferences_admin(
            id,
            albums=albums,
            avatar=avatar,
            cast=cast,
            download=download,
            email_notifications=email_notifications,
            folders=folders,
            memories=memories,
            people=people,
            purchase=purchase,
            ratings=ratings,
            recently_added=recently_added,
            shared_links=shared_links,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    def restore_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Restore a previously deleted user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.restore_user_admin(
            id="id",
        )
        """
        _response = self._raw_client.restore_user_admin(id, request_options=request_options)
        return _response.data

    def get_user_sessions_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionResponseDto]:
        """
        Retrieve all sessions for a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.get_user_sessions_admin(
            id="id",
        )
        """
        _response = self._raw_client.get_user_sessions_admin(id, request_options=request_options)
        return _response.data

    def get_user_statistics_admin(
        self,
        id: str,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStatsResponseDto:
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
        AssetStatsResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users_admin.get_user_statistics_admin(
            id="id",
        )
        """
        _response = self._raw_client.get_user_statistics_admin(
            id, is_favorite=is_favorite, is_trashed=is_trashed, visibility=visibility, request_options=request_options
        )
        return _response.data


class AsyncUsersAdminClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersAdminClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersAdminClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersAdminClient
        """
        return self._raw_client

    async def search_users_admin(
        self,
        *,
        id: typing.Optional[str] = None,
        with_deleted: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[UserAdminResponseDto]:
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
        typing.List[UserAdminResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.search_users_admin()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_users_admin(
            id=id, with_deleted=with_deleted, request_options=request_options
        )
        return _response.data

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
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.create_user_admin(
                email="email",
                name="name",
                password="password",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user_admin(
            email=email,
            name=name,
            password=password,
            avatar_color=avatar_color,
            is_admin=is_admin,
            notify=notify,
            pin_code=pin_code,
            quota_size_in_bytes=quota_size_in_bytes,
            should_change_password=should_change_password,
            storage_label=storage_label,
            request_options=request_options,
        )
        return _response.data

    async def get_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Retrieve  a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.get_user_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_admin(id, request_options=request_options)
        return _response.data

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
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.update_user_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_admin(
            id,
            avatar_color=avatar_color,
            email=email,
            is_admin=is_admin,
            name=name,
            password=password,
            pin_code=pin_code,
            quota_size_in_bytes=quota_size_in_bytes,
            should_change_password=should_change_password,
            storage_label=storage_label,
            request_options=request_options,
        )
        return _response.data

    async def delete_user_admin(
        self, id: str, *, force: typing.Optional[bool] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.delete_user_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_admin(id, force=force, request_options=request_options)
        return _response.data

    async def get_user_calendar_heatmap_admin(
        self,
        id: str,
        *,
        from_: typing.Optional[dt.date] = None,
        to: typing.Optional[dt.date] = None,
        type: typing.Optional[CalendarHeatmapType] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CalendarHeatmapResponseDto:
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
        CalendarHeatmapResponseDto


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
            await client.users_admin.get_user_calendar_heatmap_admin(
                id="id",
                from_=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
                to=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_calendar_heatmap_admin(
            id, from_=from_, to=to, type=type, request_options=request_options
        )
        return _response.data

    async def get_user_preferences_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserPreferencesResponseDto:
        """
        Retrieve the preferences of a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserPreferencesResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.get_user_preferences_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_preferences_admin(id, request_options=request_options)
        return _response.data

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
    ) -> UserPreferencesResponseDto:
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
        UserPreferencesResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.update_user_preferences_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_user_preferences_admin(
            id,
            albums=albums,
            avatar=avatar,
            cast=cast,
            download=download,
            email_notifications=email_notifications,
            folders=folders,
            memories=memories,
            people=people,
            purchase=purchase,
            ratings=ratings,
            recently_added=recently_added,
            shared_links=shared_links,
            tags=tags,
            request_options=request_options,
        )
        return _response.data

    async def restore_user_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserAdminResponseDto:
        """
        Restore a previously deleted user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserAdminResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.restore_user_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.restore_user_admin(id, request_options=request_options)
        return _response.data

    async def get_user_sessions_admin(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SessionResponseDto]:
        """
        Retrieve all sessions for a specific user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SessionResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users_admin.get_user_sessions_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_sessions_admin(id, request_options=request_options)
        return _response.data

    async def get_user_statistics_admin(
        self,
        id: str,
        *,
        is_favorite: typing.Optional[bool] = None,
        is_trashed: typing.Optional[bool] = None,
        visibility: typing.Optional[AssetVisibility] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AssetStatsResponseDto:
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
            await client.users_admin.get_user_statistics_admin(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_statistics_admin(
            id, is_favorite=is_favorite, is_trashed=is_trashed, visibility=visibility, request_options=request_options
        )
        return _response.data
