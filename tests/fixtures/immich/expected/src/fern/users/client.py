

import datetime as dt
import typing

from .. import core
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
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
from .raw_client import AsyncRawUsersClient, RawUsersClient


OMIT = typing.cast(typing.Any, ...)


class UsersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUsersClient
        """
        return self._raw_client

    def search_users(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[UserResponseDto]:
        """
        Retrieve a list of all users on the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserResponseDto]


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.search_users()
        """
        _response = self._raw_client.search_users(request_options=request_options)
        return _response.data

    def get_my_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserAdminResponseDto:
        """
        Retrieve information about the user making the API request.

        Parameters
        ----------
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
        client.users.get_my_user()
        """
        _response = self._raw_client.get_my_user(request_options=request_options)
        return _response.data

    def update_my_user(
        self,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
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
        UserAdminResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.update_my_user()
        """
        _response = self._raw_client.update_my_user(
            avatar_color=avatar_color, email=email, name=name, password=password, request_options=request_options
        )
        return _response.data

    def get_my_calendar_heatmap(
        self,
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
        client.users.get_my_calendar_heatmap(
            from_=datetime.date.fromisoformat(
                "2024-01-01",
            ),
            to=datetime.date.fromisoformat(
                "2024-01-01",
            ),
        )
        """
        _response = self._raw_client.get_my_calendar_heatmap(
            from_=from_, to=to, type=type, request_options=request_options
        )
        return _response.data

    def get_user_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> LicenseResponseDto:
        """
        Retrieve information about whether the current user has a registered product key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.get_user_license()
        """
        _response = self._raw_client.get_user_license(request_options=request_options)
        return _response.data

    def set_user_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LicenseResponseDto:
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
        LicenseResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.set_user_license(
            activation_key="activationKey",
            license_key="licenseKey",
        )
        """
        _response = self._raw_client.set_user_license(
            activation_key=activation_key, license_key=license_key, request_options=request_options
        )
        return _response.data

    def delete_user_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the registered product key for the current user.

        Parameters
        ----------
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
        client.users.delete_user_license()
        """
        _response = self._raw_client.delete_user_license(request_options=request_options)
        return _response.data

    def get_user_onboarding(self, *, request_options: typing.Optional[RequestOptions] = None) -> OnboardingResponseDto:
        """
        Retrieve the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnboardingResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.get_user_onboarding()
        """
        _response = self._raw_client.get_user_onboarding(request_options=request_options)
        return _response.data

    def set_user_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> OnboardingResponseDto:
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
        OnboardingResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.set_user_onboarding(
            is_onboarded=True,
        )
        """
        _response = self._raw_client.set_user_onboarding(is_onboarded=is_onboarded, request_options=request_options)
        return _response.data

    def delete_user_onboarding(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the onboarding status of the current user.

        Parameters
        ----------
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
        client.users.delete_user_onboarding()
        """
        _response = self._raw_client.delete_user_onboarding(request_options=request_options)
        return _response.data

    def get_my_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserPreferencesResponseDto:
        """
        Retrieve the preferences for the current user.

        Parameters
        ----------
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
        client.users.get_my_preferences()
        """
        _response = self._raw_client.get_my_preferences(request_options=request_options)
        return _response.data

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
    ) -> UserPreferencesResponseDto:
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
        UserPreferencesResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.update_my_preferences()
        """
        _response = self._raw_client.update_my_preferences(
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

    def create_profile_image(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateProfileImageResponseDto:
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
        CreateProfileImageResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.create_profile_image()
        """
        _response = self._raw_client.create_profile_image(file=file, request_options=request_options)
        return _response.data

    def delete_profile_image(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the profile image of the current user.

        Parameters
        ----------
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
        client.users.delete_profile_image()
        """
        _response = self._raw_client.delete_profile_image(request_options=request_options)
        return _response.data

    def get_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponseDto:
        """
        Retrieve a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.users.get_user(
            id="id",
        )
        """
        _response = self._raw_client.get_user(id, request_options=request_options)
        return _response.data

    def get_profile_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.Iterator[bytes]:
        """
        Retrieve the profile image file for a user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.Iterator[bytes]

        """
        with self._raw_client.get_profile_image(id, request_options=request_options) as r:
            yield from r.data


class AsyncUsersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUsersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUsersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUsersClient
        """
        return self._raw_client

    async def search_users(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[UserResponseDto]:
        """
        Retrieve a list of all users on the server.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[UserResponseDto]


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.search_users()


        asyncio.run(main())
        """
        _response = await self._raw_client.search_users(request_options=request_options)
        return _response.data

    async def get_my_user(self, *, request_options: typing.Optional[RequestOptions] = None) -> UserAdminResponseDto:
        """
        Retrieve information about the user making the API request.

        Parameters
        ----------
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
            await client.users.get_my_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_user(request_options=request_options)
        return _response.data

    async def update_my_user(
        self,
        *,
        avatar_color: typing.Optional[UserAvatarColor] = OMIT,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        password: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UserAdminResponseDto:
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
            await client.users.update_my_user()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_my_user(
            avatar_color=avatar_color, email=email, name=name, password=password, request_options=request_options
        )
        return _response.data

    async def get_my_calendar_heatmap(
        self,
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
            await client.users.get_my_calendar_heatmap(
                from_=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
                to=datetime.date.fromisoformat(
                    "2024-01-01",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_calendar_heatmap(
            from_=from_, to=to, type=type, request_options=request_options
        )
        return _response.data

    async def get_user_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> LicenseResponseDto:
        """
        Retrieve information about whether the current user has a registered product key.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LicenseResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_user_license()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_license(request_options=request_options)
        return _response.data

    async def set_user_license(
        self, *, activation_key: str, license_key: str, request_options: typing.Optional[RequestOptions] = None
    ) -> LicenseResponseDto:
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
        LicenseResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.set_user_license(
                activation_key="activationKey",
                license_key="licenseKey",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_user_license(
            activation_key=activation_key, license_key=license_key, request_options=request_options
        )
        return _response.data

    async def delete_user_license(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the registered product key for the current user.

        Parameters
        ----------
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
            await client.users.delete_user_license()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_license(request_options=request_options)
        return _response.data

    async def get_user_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> OnboardingResponseDto:
        """
        Retrieve the onboarding status of the current user.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        OnboardingResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_user_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user_onboarding(request_options=request_options)
        return _response.data

    async def set_user_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> OnboardingResponseDto:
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
        OnboardingResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.set_user_onboarding(
                is_onboarded=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_user_onboarding(
            is_onboarded=is_onboarded, request_options=request_options
        )
        return _response.data

    async def delete_user_onboarding(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the onboarding status of the current user.

        Parameters
        ----------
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
            await client.users.delete_user_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_user_onboarding(request_options=request_options)
        return _response.data

    async def get_my_preferences(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> UserPreferencesResponseDto:
        """
        Retrieve the preferences for the current user.

        Parameters
        ----------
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
            await client.users.get_my_preferences()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_my_preferences(request_options=request_options)
        return _response.data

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
    ) -> UserPreferencesResponseDto:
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
            await client.users.update_my_preferences()


        asyncio.run(main())
        """
        _response = await self._raw_client.update_my_preferences(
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

    async def create_profile_image(
        self, *, file: core.File, request_options: typing.Optional[RequestOptions] = None
    ) -> CreateProfileImageResponseDto:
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
        CreateProfileImageResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.create_profile_image()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_profile_image(file=file, request_options=request_options)
        return _response.data

    async def delete_profile_image(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete the profile image of the current user.

        Parameters
        ----------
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
            await client.users.delete_profile_image()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_profile_image(request_options=request_options)
        return _response.data

    async def get_user(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> UserResponseDto:
        """
        Retrieve a specific user by their ID.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UserResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.users.get_user(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_user(id, request_options=request_options)
        return _response.data

    async def get_profile_image(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.AsyncIterator[bytes]:
        """
        Retrieve the profile image file for a user.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration. You can pass in configuration such as `chunk_size`, and more to customize the request and response.

        Returns
        -------
        typing.AsyncIterator[bytes]

        """
        async with self._raw_client.get_profile_image(id, request_options=request_options) as r:
            async for _chunk in r.data:
                yield _chunk
