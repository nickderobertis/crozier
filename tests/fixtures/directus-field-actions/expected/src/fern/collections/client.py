

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCollectionsClient, RawCollectionsClient
from .types.create_collection_response import CreateCollectionResponse
from .types.get_collection_response import GetCollectionResponse
from .types.get_collections_response import GetCollectionsResponse
from .types.update_collection_request_meta import UpdateCollectionRequestMeta
from .types.update_collection_response import UpdateCollectionResponse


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

    def get_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionsResponse:
        """
        Returns a list of the collections available in the project.

        Parameters
        ----------
        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.get_collections()
        """
        _response = self._raw_client.get_collections(offset=offset, meta=meta, request_options=request_options)
        return _response.data

    def create_collection(
        self,
        *,
        collection: str,
        fields: typing.Sequence[typing.Dict[str, typing.Any]],
        meta: typing.Optional[str] = None,
        icon: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        display_template: typing.Optional[str] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        translation: typing.Optional[str] = OMIT,
        versioning: typing.Optional[bool] = OMIT,
        archive_field: typing.Optional[str] = OMIT,
        archive_app_filter: typing.Optional[str] = OMIT,
        archive_value: typing.Optional[str] = OMIT,
        unarchive_value: typing.Optional[str] = OMIT,
        sort_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCollectionResponse:
        """
        Create a new collection in Directus.

        Parameters
        ----------
        collection : str
            Unique name of the collection.

        fields : typing.Sequence[typing.Dict[str, typing.Any]]
            The fields contained in this collection. See the fields reference for more information. Each individual field requires field, type, and interface to be provided.

        meta : typing.Optional[str]
            What metadata to return in the response.

        icon : typing.Optional[str]
            Name of a Google Material Design Icon that's assigned to this collection.

        note : typing.Optional[str]
            A note describing the collection.

        display_template : typing.Optional[str]
            Text representation of how items from this collection are shown across the system.

        hidden : typing.Optional[bool]
            Whether or not the collection is hidden from the navigation in the admin app.

        singleton : typing.Optional[bool]
            Whether or not the collection is treated as a single object.

        translation : typing.Optional[str]
            Key value pairs of how to show this collection's name in different languages in the admin app.

        versioning : typing.Optional[bool]
            Whether or not Content Versioning is enabled for this collection.

        archive_field : typing.Optional[str]
            What field holds the archive value.

        archive_app_filter : typing.Optional[str]
            What value to use for "archived" items.

        archive_value : typing.Optional[str]
            What value to use to "unarchive" items.

        unarchive_value : typing.Optional[str]
            Whether or not to show the "archived" filter.

        sort_field : typing.Optional[str]
            The sort field in the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.create_collection(
            collection="my_collection",
            fields=[{"key": "value"}],
        )
        """
        _response = self._raw_client.create_collection(
            collection=collection,
            fields=fields,
            meta=meta,
            icon=icon,
            note=note,
            display_template=display_template,
            hidden=hidden,
            singleton=singleton,
            translation=translation,
            versioning=versioning,
            archive_field=archive_field,
            archive_app_filter=archive_app_filter,
            archive_value=archive_value,
            unarchive_value=unarchive_value,
            sort_field=sort_field,
            request_options=request_options,
        )
        return _response.data

    def get_collection(
        self, id: str, *, meta: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionResponse:
        """
        Retrieves the details of a single collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.get_collection(
            id="id",
        )
        """
        _response = self._raw_client.get_collection(id, meta=meta, request_options=request_options)
        return _response.data

    def delete_collection(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing collection. Warning: This will delete the whole collection, including the items within. Proceed with caution.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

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
        )
        client.collections.delete_collection(
            id="id",
        )
        """
        _response = self._raw_client.delete_collection(id, request_options=request_options)
        return _response.data

    def update_collection(
        self,
        id: str,
        *,
        meta: typing.Optional[str] = None,
        update_collection_request_meta: typing.Optional[UpdateCollectionRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateCollectionResponse:
        """
        Update an existing collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        update_collection_request_meta : typing.Optional[UpdateCollectionRequestMeta]
            Metadata of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.update_collection(
            id="id",
        )
        """
        _response = self._raw_client.update_collection(
            id,
            meta=meta,
            update_collection_request_meta=update_collection_request_meta,
            request_options=request_options,
        )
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

    async def get_collections(
        self,
        *,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionsResponse:
        """
        Returns a list of the collections available in the project.

        Parameters
        ----------
        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.get_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collections(offset=offset, meta=meta, request_options=request_options)
        return _response.data

    async def create_collection(
        self,
        *,
        collection: str,
        fields: typing.Sequence[typing.Dict[str, typing.Any]],
        meta: typing.Optional[str] = None,
        icon: typing.Optional[str] = OMIT,
        note: typing.Optional[str] = OMIT,
        display_template: typing.Optional[str] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        singleton: typing.Optional[bool] = OMIT,
        translation: typing.Optional[str] = OMIT,
        versioning: typing.Optional[bool] = OMIT,
        archive_field: typing.Optional[str] = OMIT,
        archive_app_filter: typing.Optional[str] = OMIT,
        archive_value: typing.Optional[str] = OMIT,
        unarchive_value: typing.Optional[str] = OMIT,
        sort_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCollectionResponse:
        """
        Create a new collection in Directus.

        Parameters
        ----------
        collection : str
            Unique name of the collection.

        fields : typing.Sequence[typing.Dict[str, typing.Any]]
            The fields contained in this collection. See the fields reference for more information. Each individual field requires field, type, and interface to be provided.

        meta : typing.Optional[str]
            What metadata to return in the response.

        icon : typing.Optional[str]
            Name of a Google Material Design Icon that's assigned to this collection.

        note : typing.Optional[str]
            A note describing the collection.

        display_template : typing.Optional[str]
            Text representation of how items from this collection are shown across the system.

        hidden : typing.Optional[bool]
            Whether or not the collection is hidden from the navigation in the admin app.

        singleton : typing.Optional[bool]
            Whether or not the collection is treated as a single object.

        translation : typing.Optional[str]
            Key value pairs of how to show this collection's name in different languages in the admin app.

        versioning : typing.Optional[bool]
            Whether or not Content Versioning is enabled for this collection.

        archive_field : typing.Optional[str]
            What field holds the archive value.

        archive_app_filter : typing.Optional[str]
            What value to use for "archived" items.

        archive_value : typing.Optional[str]
            What value to use to "unarchive" items.

        unarchive_value : typing.Optional[str]
            Whether or not to show the "archived" filter.

        sort_field : typing.Optional[str]
            The sort field in the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.create_collection(
                collection="my_collection",
                fields=[{"key": "value"}],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_collection(
            collection=collection,
            fields=fields,
            meta=meta,
            icon=icon,
            note=note,
            display_template=display_template,
            hidden=hidden,
            singleton=singleton,
            translation=translation,
            versioning=versioning,
            archive_field=archive_field,
            archive_app_filter=archive_app_filter,
            archive_value=archive_value,
            unarchive_value=unarchive_value,
            sort_field=sort_field,
            request_options=request_options,
        )
        return _response.data

    async def get_collection(
        self, id: str, *, meta: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionResponse:
        """
        Retrieves the details of a single collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.get_collection(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection(id, meta=meta, request_options=request_options)
        return _response.data

    async def delete_collection(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing collection. Warning: This will delete the whole collection, including the items within. Proceed with caution.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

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
        )


        async def main() -> None:
            await client.collections.delete_collection(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_collection(id, request_options=request_options)
        return _response.data

    async def update_collection(
        self,
        id: str,
        *,
        meta: typing.Optional[str] = None,
        update_collection_request_meta: typing.Optional[UpdateCollectionRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateCollectionResponse:
        """
        Update an existing collection.

        Parameters
        ----------
        id : str
            Unique identifier of the collection.

        meta : typing.Optional[str]
            What metadata to return in the response.

        update_collection_request_meta : typing.Optional[UpdateCollectionRequestMeta]
            Metadata of the collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.update_collection(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_collection(
            id,
            meta=meta,
            update_collection_request_meta=update_collection_request_meta,
            request_options=request_options,
        )
        return _response.data
