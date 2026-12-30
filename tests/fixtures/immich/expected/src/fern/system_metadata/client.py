

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.admin_onboarding_update_dto import AdminOnboardingUpdateDto
from ..types.reverse_geocoding_state_response_dto import ReverseGeocodingStateResponseDto
from ..types.version_check_state_response_dto import VersionCheckStateResponseDto
from .raw_client import AsyncRawSystemMetadataClient, RawSystemMetadataClient


OMIT = typing.cast(typing.Any, ...)


class SystemMetadataClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSystemMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSystemMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSystemMetadataClient
        """
        return self._raw_client

    def get_admin_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminOnboardingUpdateDto:
        """
        Retrieve the current admin onboarding status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminOnboardingUpdateDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_metadata.get_admin_onboarding()
        """
        _response = self._raw_client.get_admin_onboarding(request_options=request_options)
        return _response.data

    def update_admin_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the admin onboarding status.

        Parameters
        ----------
        is_onboarded : bool
            Is admin onboarded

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
        client.system_metadata.update_admin_onboarding(
            is_onboarded=True,
        )
        """
        _response = self._raw_client.update_admin_onboarding(is_onboarded=is_onboarded, request_options=request_options)
        return _response.data

    def get_reverse_geocoding_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReverseGeocodingStateResponseDto:
        """
        Retrieve the current state of the reverse geocoding import.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReverseGeocodingStateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_metadata.get_reverse_geocoding_state()
        """
        _response = self._raw_client.get_reverse_geocoding_state(request_options=request_options)
        return _response.data

    def get_version_check_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VersionCheckStateResponseDto:
        """
        Retrieve the current state of the version check process.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionCheckStateResponseDto


        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.system_metadata.get_version_check_state()
        """
        _response = self._raw_client.get_version_check_state(request_options=request_options)
        return _response.data


class AsyncSystemMetadataClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSystemMetadataClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSystemMetadataClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSystemMetadataClient
        """
        return self._raw_client

    async def get_admin_onboarding(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AdminOnboardingUpdateDto:
        """
        Retrieve the current admin onboarding status.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AdminOnboardingUpdateDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_metadata.get_admin_onboarding()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_admin_onboarding(request_options=request_options)
        return _response.data

    async def update_admin_onboarding(
        self, *, is_onboarded: bool, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Update the admin onboarding status.

        Parameters
        ----------
        is_onboarded : bool
            Is admin onboarded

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
            await client.system_metadata.update_admin_onboarding(
                is_onboarded=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_admin_onboarding(
            is_onboarded=is_onboarded, request_options=request_options
        )
        return _response.data

    async def get_reverse_geocoding_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> ReverseGeocodingStateResponseDto:
        """
        Retrieve the current state of the reverse geocoding import.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReverseGeocodingStateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_metadata.get_reverse_geocoding_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_reverse_geocoding_state(request_options=request_options)
        return _response.data

    async def get_version_check_state(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> VersionCheckStateResponseDto:
        """
        Retrieve the current state of the version check process.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        VersionCheckStateResponseDto


        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.system_metadata.get_version_check_state()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_version_check_state(request_options=request_options)
        return _response.data
