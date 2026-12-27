

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawUpcomingClient, RawUpcomingClient
from .types.get_api_v1upcoming_request_type import GetApiV1UpcomingRequestType
from .types.get_api_v1upcoming_response import GetApiV1UpcomingResponse


class UpcomingClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawUpcomingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawUpcomingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawUpcomingClient
        """
        return self._raw_client

    def get_api_v1upcoming(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        type: typing.Optional[GetApiV1UpcomingRequestType] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1UpcomingResponse:
        """
        Titles whose release_date is strictly in the future, movies and TV shows merged into one list sorted by release_date ascending. Titles with no announced release_date (e.g. Blade, Ghost Rider, Your Friendly Neighborhood Spider-Man) are excluded — they remain reachable via /movies and /tvshows.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        type : typing.Optional[GetApiV1UpcomingRequestType]
            Filter by content type

        continuity : typing.Optional[str]
            Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)

        multiverse_designation : typing.Optional[str]
            Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)

        is_mcu : typing.Optional[bool]
            Filter for MCU content only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1UpcomingResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.upcoming.get_api_v1upcoming(
            page=1,
            limit=10,
            continuity="MCU",
            multiverse_designation="Earth-616",
            is_mcu=True,
        )
        """
        _response = self._raw_client.get_api_v1upcoming(
            page=page,
            limit=limit,
            type=type,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data


class AsyncUpcomingClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawUpcomingClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawUpcomingClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawUpcomingClient
        """
        return self._raw_client

    async def get_api_v1upcoming(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        type: typing.Optional[GetApiV1UpcomingRequestType] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1UpcomingResponse:
        """
        Titles whose release_date is strictly in the future, movies and TV shows merged into one list sorted by release_date ascending. Titles with no announced release_date (e.g. Blade, Ghost Rider, Your Friendly Neighborhood Spider-Man) are excluded — they remain reachable via /movies and /tvshows.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        type : typing.Optional[GetApiV1UpcomingRequestType]
            Filter by content type

        continuity : typing.Optional[str]
            Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)

        multiverse_designation : typing.Optional[str]
            Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)

        is_mcu : typing.Optional[bool]
            Filter for MCU content only

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1UpcomingResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.upcoming.get_api_v1upcoming(
                page=1,
                limit=10,
                continuity="MCU",
                multiverse_designation="Earth-616",
                is_mcu=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1upcoming(
            page=page,
            limit=limit,
            type=type,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data
