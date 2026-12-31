

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.accessibility_profile import AccessibilityProfile
from ..types.preferences import Preferences
from ..types.privacy_profile import PrivacyProfile
from .raw_client import AsyncRawProfilePreferencesClient, RawProfilePreferencesClient
from .types.get_api_locale_response import GetApiLocaleResponse


OMIT = typing.cast(typing.Any, ...)


class ProfilePreferencesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfilePreferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfilePreferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfilePreferencesClient
        """
        return self._raw_client

    def read_privacy_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> PrivacyProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrivacyProfile
            Privacy profile.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.read_privacy_profile()
        """
        _response = self._raw_client.read_privacy_profile(request_options=request_options)
        return _response.data

    def write_privacy_profile(
        self, *, request: PrivacyProfile, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : PrivacyProfile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.write_privacy_profile(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.write_privacy_profile(request=request, request_options=request_options)
        return _response.data

    def get_api_accessibility_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessibilityProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessibilityProfile
            Accessibility profile.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.get_api_accessibility_profile()
        """
        _response = self._raw_client.get_api_accessibility_profile(request_options=request_options)
        return _response.data

    def write_accessibility_profile(
        self, *, request: AccessibilityProfile, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : AccessibilityProfile

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.write_accessibility_profile(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.write_accessibility_profile(request=request, request_options=request_options)
        return _response.data

    def get_api_preferences(self, *, request_options: typing.Optional[RequestOptions] = None) -> Preferences:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            General preferences.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.get_api_preferences()
        """
        _response = self._raw_client.get_api_preferences(request_options=request_options)
        return _response.data

    def write_general_preferences(
        self, *, request: Preferences, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : Preferences

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.write_general_preferences(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.write_general_preferences(request=request, request_options=request_options)
        return _response.data

    def read_locale_preference(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiLocaleResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiLocaleResponse
            Locale.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.read_locale_preference()
        """
        _response = self._raw_client.read_locale_preference(request_options=request_options)
        return _response.data

    def write_locale_preference(self, *, locale: str, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        locale : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )
        client.profile_preferences.write_locale_preference(
            locale="zh",
        )
        """
        _response = self._raw_client.write_locale_preference(locale=locale, request_options=request_options)
        return _response.data


class AsyncProfilePreferencesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfilePreferencesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfilePreferencesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfilePreferencesClient
        """
        return self._raw_client

    async def read_privacy_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> PrivacyProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrivacyProfile
            Privacy profile.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.read_privacy_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_privacy_profile(request_options=request_options)
        return _response.data

    async def write_privacy_profile(
        self, *, request: PrivacyProfile, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : PrivacyProfile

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.write_privacy_profile(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_privacy_profile(request=request, request_options=request_options)
        return _response.data

    async def get_api_accessibility_profile(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AccessibilityProfile:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AccessibilityProfile
            Accessibility profile.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.get_api_accessibility_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_accessibility_profile(request_options=request_options)
        return _response.data

    async def write_accessibility_profile(
        self, *, request: AccessibilityProfile, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : AccessibilityProfile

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.write_accessibility_profile(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_accessibility_profile(request=request, request_options=request_options)
        return _response.data

    async def get_api_preferences(self, *, request_options: typing.Optional[RequestOptions] = None) -> Preferences:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Preferences
            General preferences.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.get_api_preferences()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_preferences(request_options=request_options)
        return _response.data

    async def write_general_preferences(
        self, *, request: Preferences, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : Preferences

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.write_general_preferences(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_general_preferences(request=request, request_options=request_options)
        return _response.data

    async def read_locale_preference(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetApiLocaleResponse:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiLocaleResponse
            Locale.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.read_locale_preference()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_locale_preference(request_options=request_options)
        return _response.data

    async def write_locale_preference(
        self, *, locale: str, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        locale : str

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
            auditor_admin_token="YOUR_AUDITOR_ADMIN_TOKEN",
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.profile_preferences.write_locale_preference(
                locale="zh",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.write_locale_preference(locale=locale, request_options=request_options)
        return _response.data
