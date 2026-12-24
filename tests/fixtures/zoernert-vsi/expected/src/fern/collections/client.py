

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.collection import Collection
from .raw_client import AsyncRawCollectionsClient, RawCollectionsClient
from .types.get_collections_id_response import GetCollectionsIdResponse
from .types.get_collections_id_stats_response import GetCollectionsIdStatsResponse
from .types.post_collections_response import PostCollectionsResponse


OMIT = typing.cast(typing.Any, ...)


class CollectionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCollectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCollectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCollectionsClient
        """
        return self._raw_client

    def list_users_collections(
        self,
        *,
        include_stats: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Collection]:
        """
        Parameters
        ----------
        include_stats : typing.Optional[bool]
            Include collection statistics

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collection]
            List of collections with statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.list_users_collections()
        """
        _response = self._raw_client.list_users_collections(
            include_stats=include_stats, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    def create_a_new_collection(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCollectionsResponse
            Collection created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.create_a_new_collection(
            name="name",
        )
        """
        _response = self._raw_client.create_a_new_collection(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    def get_collection_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdResponse
            Collection details with statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.get_collection_details(
            id=1,
        )
        """
        _response = self._raw_client.get_collection_details(id, request_options=request_options)
        return _response.data

    def update_collection(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.update_collection(
            id=1,
        )
        """
        _response = self._raw_client.update_collection(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_collection_and_all_its_documents(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.delete_collection_and_all_its_documents(
            id=1,
        )
        """
        _response = self._raw_client.delete_collection_and_all_its_documents(id, request_options=request_options)
        return _response.data

    def get_collection_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsIdStatsResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdStatsResponse
            Collection statistics

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.collections.get_collection_statistics(
            id=1,
        )
        """
        _response = self._raw_client.get_collection_statistics(id, request_options=request_options)
        return _response.data


class AsyncCollectionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCollectionsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCollectionsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCollectionsClient
        """
        return self._raw_client

    async def list_users_collections(
        self,
        *,
        include_stats: typing.Optional[bool] = None,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[Collection]:
        """
        Parameters
        ----------
        include_stats : typing.Optional[bool]
            Include collection statistics

        page : typing.Optional[int]

        limit : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Collection]
            List of collections with statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.list_users_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_users_collections(
            include_stats=include_stats, page=page, limit=limit, request_options=request_options
        )
        return _response.data

    async def create_a_new_collection(
        self,
        *,
        name: str,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostCollectionsResponse:
        """
        Parameters
        ----------
        name : str

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCollectionsResponse
            Collection created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.create_a_new_collection(
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_collection(
            name=name, description=description, request_options=request_options
        )
        return _response.data

    async def get_collection_details(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsIdResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdResponse
            Collection details with statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.get_collection_details(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_details(id, request_options=request_options)
        return _response.data

    async def update_collection(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        description : typing.Optional[str]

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.update_collection(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_collection(
            id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_collection_and_all_its_documents(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int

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
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.delete_collection_and_all_its_documents(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_collection_and_all_its_documents(id, request_options=request_options)
        return _response.data

    async def get_collection_statistics(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionsIdStatsResponse:
        """
        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsIdStatsResponse
            Collection statistics

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.collections.get_collection_statistics(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_statistics(id, request_options=request_options)
        return _response.data
