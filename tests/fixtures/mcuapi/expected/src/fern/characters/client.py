

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.character import Character
from .raw_client import AsyncRawCharactersClient, RawCharactersClient
from .types.get_api_v1characters_character_id_movies_response_item import (
    GetApiV1CharactersCharacterIdMoviesResponseItem,
)
from .types.get_api_v1characters_character_id_tvshows_response_item import (
    GetApiV1CharactersCharacterIdTvshowsResponseItem,
)
from .types.get_api_v1characters_movie_movie_id_response_item import GetApiV1CharactersMovieMovieIdResponseItem
from .types.get_api_v1characters_response import GetApiV1CharactersResponse
from .types.get_api_v1characters_tvshow_tvshow_id_response_item import GetApiV1CharactersTvshowTvshowIdResponseItem


class CharactersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCharactersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCharactersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCharactersClient
        """
        return self._raw_client

    def get_api_v1characters(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1CharactersResponse:
        """
        List all characters across the multiverse

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated character properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        continuity : typing.Optional[str]
            Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)

        multiverse_designation : typing.Optional[str]
            Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1CharactersResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters(
            page=1,
            limit=10,
            columns="name,alias,continuity",
            order="name,ASC;continuity,DESC",
            filter="name=Iron Man;continuity=MCU",
            continuity="MCU",
            multiverse_designation="Earth-616",
        )
        """
        _response = self._raw_client.get_api_v1characters(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            request_options=request_options,
        )
        return _response.data

    def get_api_v1characters_character_id(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Character:
        """
        Get a character by ID

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Character
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters_character_id(
            character_id=1,
        )
        """
        _response = self._raw_client.get_api_v1characters_character_id(character_id, request_options=request_options)
        return _response.data

    def get_api_v1characters_movie_movie_id(
        self, movie_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersMovieMovieIdResponseItem]:
        """
        Get all characters that appear in a specific movie

        Parameters
        ----------
        movie_id : int
            Movie ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersMovieMovieIdResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters_movie_movie_id(
            movie_id=1,
        )
        """
        _response = self._raw_client.get_api_v1characters_movie_movie_id(movie_id, request_options=request_options)
        return _response.data

    def get_api_v1characters_tvshow_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersTvshowTvshowIdResponseItem]:
        """
        Get all characters that appear in a specific TV show

        Parameters
        ----------
        tvshow_id : int
            TV Show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersTvshowTvshowIdResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters_tvshow_tvshow_id(
            tvshow_id=1,
        )
        """
        _response = self._raw_client.get_api_v1characters_tvshow_tvshow_id(tvshow_id, request_options=request_options)
        return _response.data

    def get_api_v1characters_character_id_movies(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersCharacterIdMoviesResponseItem]:
        """
        Get all movies a specific character appears in, with the role type of each appearance

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersCharacterIdMoviesResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters_character_id_movies(
            character_id=1,
        )
        """
        _response = self._raw_client.get_api_v1characters_character_id_movies(
            character_id, request_options=request_options
        )
        return _response.data

    def get_api_v1characters_character_id_tvshows(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersCharacterIdTvshowsResponseItem]:
        """
        Get all TV shows a specific character appears in, with the role type of each appearance

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersCharacterIdTvshowsResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.characters.get_api_v1characters_character_id_tvshows(
            character_id=1,
        )
        """
        _response = self._raw_client.get_api_v1characters_character_id_tvshows(
            character_id, request_options=request_options
        )
        return _response.data


class AsyncCharactersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCharactersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCharactersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCharactersClient
        """
        return self._raw_client

    async def get_api_v1characters(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        continuity: typing.Optional[str] = None,
        multiverse_designation: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1CharactersResponse:
        """
        List all characters across the multiverse

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated character properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        continuity : typing.Optional[str]
            Filter by continuity/universe (e.g., MCU, FOX X-Men Universe)

        multiverse_designation : typing.Optional[str]
            Filter by multiverse Earth designation (e.g., Earth-616, Earth-838)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1CharactersResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters(
                page=1,
                limit=10,
                columns="name,alias,continuity",
                order="name,ASC;continuity,DESC",
                filter="name=Iron Man;continuity=MCU",
                continuity="MCU",
                multiverse_designation="Earth-616",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters(
            page=page,
            limit=limit,
            columns=columns,
            order=order,
            filter=filter,
            continuity=continuity,
            multiverse_designation=multiverse_designation,
            request_options=request_options,
        )
        return _response.data

    async def get_api_v1characters_character_id(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Character:
        """
        Get a character by ID

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Character
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters_character_id(
                character_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters_character_id(
            character_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1characters_movie_movie_id(
        self, movie_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersMovieMovieIdResponseItem]:
        """
        Get all characters that appear in a specific movie

        Parameters
        ----------
        movie_id : int
            Movie ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersMovieMovieIdResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters_movie_movie_id(
                movie_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters_movie_movie_id(
            movie_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1characters_tvshow_tvshow_id(
        self, tvshow_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersTvshowTvshowIdResponseItem]:
        """
        Get all characters that appear in a specific TV show

        Parameters
        ----------
        tvshow_id : int
            TV Show ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersTvshowTvshowIdResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters_tvshow_tvshow_id(
                tvshow_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters_tvshow_tvshow_id(
            tvshow_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1characters_character_id_movies(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersCharacterIdMoviesResponseItem]:
        """
        Get all movies a specific character appears in, with the role type of each appearance

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersCharacterIdMoviesResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters_character_id_movies(
                character_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters_character_id_movies(
            character_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1characters_character_id_tvshows(
        self, character_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1CharactersCharacterIdTvshowsResponseItem]:
        """
        Get all TV shows a specific character appears in, with the role type of each appearance

        Parameters
        ----------
        character_id : int
            Character ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1CharactersCharacterIdTvshowsResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.characters.get_api_v1characters_character_id_tvshows(
                character_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1characters_character_id_tvshows(
            character_id, request_options=request_options
        )
        return _response.data
