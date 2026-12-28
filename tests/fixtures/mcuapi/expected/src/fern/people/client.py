

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.person import Person
from .raw_client import AsyncRawPeopleClient, RawPeopleClient
from .types.get_api_v1people_person_id_characters_response_item import GetApiV1PeoplePersonIdCharactersResponseItem
from .types.get_api_v1people_person_id_titles_response_item import GetApiV1PeoplePersonIdTitlesResponseItem
from .types.get_api_v1people_response import GetApiV1PeopleResponse


class PeopleClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPeopleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPeopleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPeopleClient
        """
        return self._raw_client

    def get_api_v1people(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1PeopleResponse:
        """
        List all people (actors and directors) normalized out of the played_by/directed_by fields on characters, movies, and TV shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated person properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1PeopleResponse
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.people.get_api_v1people(
            page=1,
            limit=10,
            columns="name",
            order="name,ASC",
            filter="name=Robert Downey Jr.",
        )
        """
        _response = self._raw_client.get_api_v1people(
            page=page, limit=limit, columns=columns, order=order, filter=filter, request_options=request_options
        )
        return _response.data

    def get_api_v1people_person_id(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Person:
        """
        Get a person by ID

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Person
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.people.get_api_v1people_person_id(
            person_id=1,
        )
        """
        _response = self._raw_client.get_api_v1people_person_id(person_id, request_options=request_options)
        return _response.data

    def get_api_v1people_person_id_characters(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1PeoplePersonIdCharactersResponseItem]:
        """
        Get every character a person has played, in the order they appear in the character's played_by field

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1PeoplePersonIdCharactersResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.people.get_api_v1people_person_id_characters(
            person_id=1,
        )
        """
        _response = self._raw_client.get_api_v1people_person_id_characters(person_id, request_options=request_options)
        return _response.data

    def get_api_v1people_person_id_titles(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1PeoplePersonIdTitlesResponseItem]:
        """
        Get every movie and TV show a person directed, merged and sorted by release date

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1PeoplePersonIdTitlesResponseItem]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.people.get_api_v1people_person_id_titles(
            person_id=1,
        )
        """
        _response = self._raw_client.get_api_v1people_person_id_titles(person_id, request_options=request_options)
        return _response.data


class AsyncPeopleClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPeopleClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPeopleClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPeopleClient
        """
        return self._raw_client

    async def get_api_v1people(
        self,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        columns: typing.Optional[str] = None,
        order: typing.Optional[str] = None,
        filter: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetApiV1PeopleResponse:
        """
        List all people (actors and directors) normalized out of the played_by/directed_by fields on characters, movies, and TV shows

        Parameters
        ----------
        page : typing.Optional[int]
            Page number. Defaults to 1. Supplied values must be positive integers.

        limit : typing.Optional[int]
            Items per page. Defaults to 10; supplied values must be positive integers no greater than 100.

        columns : typing.Optional[str]
            Comma-separated person properties to be returned. unsupported values return 400

        order : typing.Optional[str]
            Order by column and sorting type (ASC, DESC). Multiple clauses can be separated by semicolons; unsupported values return 400

        filter : typing.Optional[str]
            Filter by column=value. Multiple clauses can be separated by semicolons; unsupported values return 400

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetApiV1PeopleResponse
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.people.get_api_v1people(
                page=1,
                limit=10,
                columns="name",
                order="name,ASC",
                filter="name=Robert Downey Jr.",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1people(
            page=page, limit=limit, columns=columns, order=order, filter=filter, request_options=request_options
        )
        return _response.data

    async def get_api_v1people_person_id(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Person:
        """
        Get a person by ID

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Person
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.people.get_api_v1people_person_id(
                person_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1people_person_id(person_id, request_options=request_options)
        return _response.data

    async def get_api_v1people_person_id_characters(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1PeoplePersonIdCharactersResponseItem]:
        """
        Get every character a person has played, in the order they appear in the character's played_by field

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1PeoplePersonIdCharactersResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.people.get_api_v1people_person_id_characters(
                person_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1people_person_id_characters(
            person_id, request_options=request_options
        )
        return _response.data

    async def get_api_v1people_person_id_titles(
        self, person_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[GetApiV1PeoplePersonIdTitlesResponseItem]:
        """
        Get every movie and TV show a person directed, merged and sorted by release date

        Parameters
        ----------
        person_id : int
            Person ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetApiV1PeoplePersonIdTitlesResponseItem]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.people.get_api_v1people_person_id_titles(
                person_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_api_v1people_person_id_titles(person_id, request_options=request_options)
        return _response.data
