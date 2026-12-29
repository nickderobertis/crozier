

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_profile_response import GetProfileResponse
from ..types.limits_response import LimitsResponse
from ..types.pastes_list_response import PastesListResponse
from .raw_client import AsyncRawProfileClient, RawProfileClient


class ProfileClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProfileClient
        """
        return self._raw_client

    def get_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> LimitsResponse:
        """
        Returns the limits of Public API usage for the current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LimitsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.get_limits()
        """
        _response = self._raw_client.get_limits(request_options=request_options)
        return _response.data

    def get_pastes(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PastesListResponse:
        """
        Returns a list of pastes that belong to the current user

        Parameters
        ----------
        offset : typing.Optional[int]
            Number of pastes to skip

        limit : typing.Optional[int]
            Maximum number of pastes to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PastesListResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.get_pastes()
        """
        _response = self._raw_client.get_pastes(offset=offset, limit=limit, request_options=request_options)
        return _response.data

    def get_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetProfileResponse:
        """
        Returns the profile of the current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProfileResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.profile.get_profile()
        """
        _response = self._raw_client.get_profile(request_options=request_options)
        return _response.data


class AsyncProfileClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProfileClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProfileClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProfileClient
        """
        return self._raw_client

    async def get_limits(self, *, request_options: typing.Optional[RequestOptions] = None) -> LimitsResponse:
        """
        Returns the limits of Public API usage for the current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        LimitsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.get_limits()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_limits(request_options=request_options)
        return _response.data

    async def get_pastes(
        self,
        *,
        offset: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PastesListResponse:
        """
        Returns a list of pastes that belong to the current user

        Parameters
        ----------
        offset : typing.Optional[int]
            Number of pastes to skip

        limit : typing.Optional[int]
            Maximum number of pastes to return

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PastesListResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.get_pastes()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pastes(offset=offset, limit=limit, request_options=request_options)
        return _response.data

    async def get_profile(self, *, request_options: typing.Optional[RequestOptions] = None) -> GetProfileResponse:
        """
        Returns the profile of the current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetProfileResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.profile.get_profile()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_profile(request_options=request_options)
        return _response.data
