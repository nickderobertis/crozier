

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawSearchesClient, RawSearchesClient
from .types.create_search_response import CreateSearchResponse
from .types.delete_search_response import DeleteSearchResponse
from .types.get_default_search_response import GetDefaultSearchResponse
from .types.get_search_response import GetSearchResponse
from .types.list_searches_response import ListSearchesResponse
from .types.update_search_response import UpdateSearchResponse


OMIT = typing.cast(typing.Any, ...)


class SearchesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSearchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSearchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSearchesClient
        """
        return self._raw_client

    def list_searches(
        self, *, include_default: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListSearchesResponse:
        """
        Get all saved searches for the authenticated user

        Parameters
        ----------
        include_default : typing.Optional[bool]
            Whether to include default searches

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSearchesResponse
            Searches retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.list_searches()
        """
        _response = self._raw_client.list_searches(include_default=include_default, request_options=request_options)
        return _response.data

    def create_search(
        self,
        *,
        name: str,
        filter: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSearchResponse:
        """
        Create a new saved search

        Parameters
        ----------
        name : str
            Name of the saved search

        filter : typing.Dict[str, typing.Any]
            Search filter criteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSearchResponse
            Search created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.create_search(
            name="name",
            filter={"key": "value"},
        )
        """
        _response = self._raw_client.create_search(name=name, filter=filter, request_options=request_options)
        return _response.data

    def get_default_search(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDefaultSearchResponse:
        """
        Get the default saved search

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDefaultSearchResponse
            Default search retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.get_default_search()
        """
        _response = self._raw_client.get_default_search(request_options=request_options)
        return _response.data

    def get_search(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> GetSearchResponse:
        """
        Get a specific saved search

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSearchResponse
            Search retrieved successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.get_search(
            id="id",
        )
        """
        _response = self._raw_client.get_search(id, request_options=request_options)
        return _response.data

    def update_search(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        filter: typing.Dict[str, typing.Any],
        owner_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSearchResponse:
        """
        Update a saved search

        Parameters
        ----------
        id_ : str

        id : str
            Unique identifier for the saved search

        name : str
            Name of the saved search

        filter : typing.Dict[str, typing.Any]
            Search filter criteria

        owner_id : str
            ID of the search owner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSearchResponse
            Search updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.update_search(
            id_="id",
            id="id",
            name="name",
            filter={"key": "value"},
            owner_id="ownerId",
        )
        """
        _response = self._raw_client.update_search(
            id_, id=id, name=name, filter=filter, owner_id=owner_id, request_options=request_options
        )
        return _response.data

    def delete_search(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteSearchResponse:
        """
        Delete a saved search

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteSearchResponse
            Search deleted successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.searches.delete_search(
            id="id",
        )
        """
        _response = self._raw_client.delete_search(id, request_options=request_options)
        return _response.data


class AsyncSearchesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSearchesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSearchesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSearchesClient
        """
        return self._raw_client

    async def list_searches(
        self, *, include_default: typing.Optional[bool] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> ListSearchesResponse:
        """
        Get all saved searches for the authenticated user

        Parameters
        ----------
        include_default : typing.Optional[bool]
            Whether to include default searches

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListSearchesResponse
            Searches retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.list_searches()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_searches(
            include_default=include_default, request_options=request_options
        )
        return _response.data

    async def create_search(
        self,
        *,
        name: str,
        filter: typing.Dict[str, typing.Any],
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSearchResponse:
        """
        Create a new saved search

        Parameters
        ----------
        name : str
            Name of the saved search

        filter : typing.Dict[str, typing.Any]
            Search filter criteria

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSearchResponse
            Search created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.create_search(
                name="name",
                filter={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_search(name=name, filter=filter, request_options=request_options)
        return _response.data

    async def get_default_search(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetDefaultSearchResponse:
        """
        Get the default saved search

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetDefaultSearchResponse
            Default search retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.get_default_search()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_default_search(request_options=request_options)
        return _response.data

    async def get_search(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetSearchResponse:
        """
        Get a specific saved search

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetSearchResponse
            Search retrieved successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.get_search(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_search(id, request_options=request_options)
        return _response.data

    async def update_search(
        self,
        id_: str,
        *,
        id: str,
        name: str,
        filter: typing.Dict[str, typing.Any],
        owner_id: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSearchResponse:
        """
        Update a saved search

        Parameters
        ----------
        id_ : str

        id : str
            Unique identifier for the saved search

        name : str
            Name of the saved search

        filter : typing.Dict[str, typing.Any]
            Search filter criteria

        owner_id : str
            ID of the search owner

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSearchResponse
            Search updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.update_search(
                id_="id",
                id="id",
                name="name",
                filter={"key": "value"},
                owner_id="ownerId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_search(
            id_, id=id, name=name, filter=filter, owner_id=owner_id, request_options=request_options
        )
        return _response.data

    async def delete_search(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteSearchResponse:
        """
        Delete a saved search

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteSearchResponse
            Search deleted successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.searches.delete_search(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_search(id, request_options=request_options)
        return _response.data
