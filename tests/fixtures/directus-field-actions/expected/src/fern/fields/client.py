

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawFieldsClient, RawFieldsClient
from .types.create_field_request_meta import CreateFieldRequestMeta
from .types.create_field_request_schema import CreateFieldRequestSchema
from .types.create_field_response import CreateFieldResponse
from .types.get_collection_field_response import GetCollectionFieldResponse
from .types.get_collection_fields_response import GetCollectionFieldsResponse
from .types.get_fields_response import GetFieldsResponse
from .types.update_field_request_meta import UpdateFieldRequestMeta
from .types.update_field_request_schema import UpdateFieldRequestSchema
from .types.update_field_response import UpdateFieldResponse


OMIT = typing.cast(typing.Any, ...)


class FieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawFieldsClient
        """
        return self._raw_client

    def get_fields(
        self,
        *,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFieldsResponse:
        """
        Returns a list of the fields available in the project.

        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFieldsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fields.get_fields()
        """
        _response = self._raw_client.get_fields(limit=limit, sort=sort, request_options=request_options)
        return _response.data

    def get_collection_fields(
        self,
        collection: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionFieldsResponse:
        """
        Returns a list of the fields available in the given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionFieldsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fields.get_collection_fields(
            collection="collection",
        )
        """
        _response = self._raw_client.get_collection_fields(collection, sort=sort, request_options=request_options)
        return _response.data

    def create_field(
        self,
        collection: str,
        *,
        field: str,
        type: str,
        schema: typing.Optional[CreateFieldRequestSchema] = OMIT,
        meta: typing.Optional[CreateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFieldResponse:
        """
        Create a new field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        field : str
            Unique name of the field. Field name is unique within the collection.

        type : str
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[CreateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[CreateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFieldResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fields.create_field(
            collection="collection",
            field="id",
            type="integer",
        )
        """
        _response = self._raw_client.create_field(
            collection, field=field, type=type, schema=schema, meta=meta, request_options=request_options
        )
        return _response.data

    def get_collection_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionFieldResponse:
        """
        Retrieves the details of a single field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionFieldResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fields.get_collection_field(
            collection="collection",
            id="id",
        )
        """
        _response = self._raw_client.get_collection_field(collection, id, request_options=request_options)
        return _response.data

    def delete_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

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
        client.fields.delete_field(
            collection="collection",
            id="id",
        )
        """
        _response = self._raw_client.delete_field(collection, id, request_options=request_options)
        return _response.data

    def update_field(
        self,
        collection: str,
        id: str,
        *,
        field: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        schema: typing.Optional[UpdateFieldRequestSchema] = OMIT,
        meta: typing.Optional[UpdateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFieldResponse:
        """
        Update an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        field : typing.Optional[str]
            Unique name of the field. Field name is unique within the collection.

        type : typing.Optional[str]
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[UpdateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[UpdateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFieldResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.fields.update_field(
            collection="collection",
            id="id",
        )
        """
        _response = self._raw_client.update_field(
            collection, id, field=field, type=type, schema=schema, meta=meta, request_options=request_options
        )
        return _response.data


class AsyncFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawFieldsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawFieldsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawFieldsClient
        """
        return self._raw_client

    async def get_fields(
        self,
        *,
        limit: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetFieldsResponse:
        """
        Returns a list of the fields available in the project.

        Parameters
        ----------
        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetFieldsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fields.get_fields()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_fields(limit=limit, sort=sort, request_options=request_options)
        return _response.data

    async def get_collection_fields(
        self,
        collection: str,
        *,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCollectionFieldsResponse:
        """
        Returns a list of the fields available in the given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionFieldsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fields.get_collection_fields(
                collection="collection",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_fields(collection, sort=sort, request_options=request_options)
        return _response.data

    async def create_field(
        self,
        collection: str,
        *,
        field: str,
        type: str,
        schema: typing.Optional[CreateFieldRequestSchema] = OMIT,
        meta: typing.Optional[CreateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateFieldResponse:
        """
        Create a new field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        field : str
            Unique name of the field. Field name is unique within the collection.

        type : str
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[CreateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[CreateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateFieldResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fields.create_field(
                collection="collection",
                field="id",
                type="integer",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_field(
            collection, field=field, type=type, schema=schema, meta=meta, request_options=request_options
        )
        return _response.data

    async def get_collection_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCollectionFieldResponse:
        """
        Retrieves the details of a single field in a given collection.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCollectionFieldResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fields.get_collection_field(
                collection="collection",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_field(collection, id, request_options=request_options)
        return _response.data

    async def delete_field(
        self, collection: str, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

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
            await client.fields.delete_field(
                collection="collection",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_field(collection, id, request_options=request_options)
        return _response.data

    async def update_field(
        self,
        collection: str,
        id: str,
        *,
        field: typing.Optional[str] = OMIT,
        type: typing.Optional[str] = OMIT,
        schema: typing.Optional[UpdateFieldRequestSchema] = OMIT,
        meta: typing.Optional[UpdateFieldRequestMeta] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateFieldResponse:
        """
        Update an existing field.

        Parameters
        ----------
        collection : str
            Unique identifier of the collection the item resides in.

        id : str
            Unique identifier of the field.

        field : typing.Optional[str]
            Unique name of the field. Field name is unique within the collection.

        type : typing.Optional[str]
            Directus specific data type. Used to cast values in the API.

        schema : typing.Optional[UpdateFieldRequestSchema]
            The schema info.

        meta : typing.Optional[UpdateFieldRequestMeta]
            The meta info.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateFieldResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.fields.update_field(
                collection="collection",
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_field(
            collection, id, field=field, type=type, schema=schema, meta=meta, request_options=request_options
        )
        return _response.data
