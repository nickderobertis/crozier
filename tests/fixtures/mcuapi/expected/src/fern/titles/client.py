

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawTitlesClient, RawTitlesClient
from .types.get_api_v1titles_request_type import GetApiV1TitlesRequestType
from .types.get_api_v1titles_response import GetApiV1TitlesResponse


class TitlesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawTitlesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawTitlesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawTitlesClient
        """
        return self._raw_client

    def get_api_v1titles(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        type: typing.Optional[GetApiV1TitlesRequestType] = None,
        studio: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1TitlesResponse:
        """
        Movies and TV shows merged into one paged, filterable collection, joined in Postgres via UNION ALL. Unlike /upcoming, undated announced titles (e.g. Blade) are included, sorted last under the default release_date ascending order.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated title properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400. Defaults to release_date,ASC with undated titles sorted last.

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        type : typing.Optional[GetApiV1TitlesRequestType]
            Filter by content type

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
        GetApiV1TitlesResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.titles.get_api_v1titles(
            page=1,
            limit=10,
            columns="title,release_date,phase",
            order="release_date,ASC",
            filter="title=Iron;phase=1",
            studio="FOX",
            continuity="MCU",
            multiverse_designation="Earth-616",
            is_mcu=True,
        )
        """
        _response = self._raw_client.get_api_v1titles(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            type=type,
            studio=studio,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data


class AsyncTitlesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawTitlesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawTitlesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawTitlesClient
        """
        return self._raw_client

    async def get_api_v1titles(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        type: typing.Optional[GetApiV1TitlesRequestType] = None,
        studio: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        is_mcu: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1TitlesResponse:
        """
        Movies and TV shows merged into one paged, filterable collection, joined in Postgres via UNION ALL. Unlike /upcoming, undated announced titles (e.g. Blade) are included, sorted last under the default release_date ascending order.

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated title properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400. Defaults to release_date,ASC with undated titles sorted last.

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        type : typing.Optional[GetApiV1TitlesRequestType]
            Filter by content type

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
        GetApiV1TitlesResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.titles.get_api_v1titles(
                page=1,
                limit=10,
                columns="title,release_date,phase",
                order="release_date,ASC",
                filter="title=Iron;phase=1",
                studio="FOX",
                continuity="MCU",
                multiverse_designation="Earth-616",
                is_mcu=True,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1titles(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            type=type,
            studio=studio,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            is_mcu=is_mcu,
            request_options=request_options,
        )
        return _response.data
