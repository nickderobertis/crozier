

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.tv_show import TvShow
from .raw_client import AsyncRawTvShowsClient, RawTvShowsClient
from .types.get_api_v1tvshows_response import GetApiV1TvshowsResponse


class TvShowsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTvShowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTvShowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTvShowsClient
        """
        return self._raw_client

    def get_api_v1tvshows(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        studio: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1TvshowsResponse:
        """
        List all tv shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated TV show properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        studio : typing.Optional[str]
            Filter by production studio (e.g., Marvel Studios, FOX, Sony)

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
        GetApiV1TvshowsResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.tv_shows.get_api_v1tvshows(
            page=1,
            limit=10,
            columns="title,release_date,phase",
            order="release_date,DESC;title,ASC",
            filter="title=Wanda;phase=4",
            studio="Marvel Studios",
            continuity="MCU",
            multiverse_designation="Earth-616",
            is_mcu=True,
        )
        """
        _response = self._raw_client.get_api_v1tvshows(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            studio=studio,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data

    def get_api_v1tvshows_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TvShow:
        """
        List a tv show by ID

        Parameters
        ----------
        tvshow_id : int
            TV Show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TvShow
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.tv_shows.get_api_v1tvshows_tvshow_id(
            tvshow_id=1,
        )
        """
        _response = self._raw_client.get_api_v1tvshows_tvshow_id(tvshow_id, request_options=request_options)
        return _response.data


class AsyncTvShowsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTvShowsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTvShowsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTvShowsClient
        """
        return self._raw_client

    async def get_api_v1tvshows(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        studio: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1TvshowsResponse:
        """
        List all tv shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated TV show properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        studio : typing.Optional[str]
            Filter by production studio (e.g., Marvel Studios, FOX, Sony)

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
        GetApiV1TvshowsResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.tv_shows.get_api_v1tvshows(
                page=1,
                limit=10,
                columns="title,release_date,phase",
                order="release_date,DESC;title,ASC",
                filter="title=Wanda;phase=4",
                studio="Marvel Studios",
                continuity="MCU",
                multiverse_designation="Earth-616",
                is_mcu=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1tvshows(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            studio=studio,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data

    async def get_api_v1tvshows_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> TvShow:
        """
        List a tv show by ID

        Parameters
        ----------
        tvshow_id : int
            TV Show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        TvShow
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.tv_shows.get_api_v1tvshows_tvshow_id(
                tvshow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1tvshows_tvshow_id(tvshow_id, request_options=request_options)
        return _response.data
