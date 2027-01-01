

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawRelationsClient, RawRelationsClient
from .types.create_relation_response import CreateRelationResponse
from .types.get_relation_response import GetRelationResponse
from .types.get_relations_response import GetRelationsResponse
from .types.update_relation_response import UpdateRelationResponse


OMIT = typing.cast(typing.Any, ...)


class RelationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawRelationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawRelationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawRelationsClient
        """
        return self._raw_client

    def get_relations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRelationsResponse:
        """
        List the relations.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRelationsResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.relations.get_relations()
        """
        _response = self._raw_client.get_relations(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            page=page,
            request_options=request_options,
        )
        return _response.data

    def create_relation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        collection_many: typing.Optional[str] = OMIT,
        collection_one: typing.Optional[str] = OMIT,
        field_many: typing.Optional[str] = OMIT,
        field_one: typing.Optional[str] = OMIT,
        junction_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRelationResponse:
        """
        Create a new relation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection_many : typing.Optional[str]
            Collection that has the field that holds the foreign key.

        collection_one : typing.Optional[str]
            Collection on the _one_ side of the relationship.

        field_many : typing.Optional[str]
            Foreign key. Field that holds the primary key of the related collection.

        field_one : typing.Optional[str]
            Alias column that serves as the _one_ side of the relationship.

        junction_field : typing.Optional[str]
            Field on the junction table that holds the primary key of the related collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRelationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.relations.create_relation()
        """
        _response = self._raw_client.create_relation(
            fields=fields,
            meta=meta,
            collection_many=collection_many,
            collection_one=collection_one,
            field_many=field_many,
            field_one=field_one,
            junction_field=junction_field,
            request_options=request_options,
        )
        return _response.data

    def get_relation(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRelationResponse:
        """
        Retrieve a single relation by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRelationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.relations.get_relation(
            id=1,
        )
        """
        _response = self._raw_client.get_relation(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    def delete_relation(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing relation.

        Parameters
        ----------
        id : int
            Index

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
        client.relations.delete_relation(
            id=1,
        )
        """
        _response = self._raw_client.delete_relation(id, request_options=request_options)
        return _response.data

    def update_relation(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        collection_many: typing.Optional[str] = OMIT,
        collection_one: typing.Optional[str] = OMIT,
        field_many: typing.Optional[str] = OMIT,
        field_one: typing.Optional[str] = OMIT,
        junction_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRelationResponse:
        """
        Update an existing relation

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection_many : typing.Optional[str]
            Collection that has the field that holds the foreign key.

        collection_one : typing.Optional[str]
            Collection on the _one_ side of the relationship.

        field_many : typing.Optional[str]
            Foreign key. Field that holds the primary key of the related collection.

        field_one : typing.Optional[str]
            Alias column that serves as the _one_ side of the relationship.

        junction_field : typing.Optional[str]
            Field on the junction table that holds the primary key of the related collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRelationResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.relations.update_relation(
            id=1,
        )
        """
        _response = self._raw_client.update_relation(
            id,
            fields=fields,
            meta=meta,
            collection_many=collection_many,
            collection_one=collection_one,
            field_many=field_many,
            field_one=field_one,
            junction_field=junction_field,
            request_options=request_options,
        )
        return _response.data


class AsyncRelationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawRelationsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawRelationsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawRelationsClient
        """
        return self._raw_client

    async def get_relations(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        page: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRelationsResponse:
        """
        List the relations.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        meta : typing.Optional[str]
            What metadata to return in the response.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        page : typing.Optional[int]
            Cursor for use in pagination. Often used in combination with limit.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRelationsResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.relations.get_relations()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_relations(
            fields=fields,
            limit=limit,
            offset=offset,
            meta=meta,
            sort=sort,
            filter=filter,
            search=search,
            page=page,
            request_options=request_options,
        )
        return _response.data

    async def create_relation(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        collection_many: typing.Optional[str] = OMIT,
        collection_one: typing.Optional[str] = OMIT,
        field_many: typing.Optional[str] = OMIT,
        field_one: typing.Optional[str] = OMIT,
        junction_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateRelationResponse:
        """
        Create a new relation.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection_many : typing.Optional[str]
            Collection that has the field that holds the foreign key.

        collection_one : typing.Optional[str]
            Collection on the _one_ side of the relationship.

        field_many : typing.Optional[str]
            Foreign key. Field that holds the primary key of the related collection.

        field_one : typing.Optional[str]
            Alias column that serves as the _one_ side of the relationship.

        junction_field : typing.Optional[str]
            Field on the junction table that holds the primary key of the related collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateRelationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.relations.create_relation()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_relation(
            fields=fields,
            meta=meta,
            collection_many=collection_many,
            collection_one=collection_one,
            field_many=field_many,
            field_one=field_one,
            junction_field=junction_field,
            request_options=request_options,
        )
        return _response.data

    async def get_relation(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetRelationResponse:
        """
        Retrieve a single relation by unique identifier.

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetRelationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.relations.get_relation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_relation(id, fields=fields, meta=meta, request_options=request_options)
        return _response.data

    async def delete_relation(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an existing relation.

        Parameters
        ----------
        id : int
            Index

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
            await client.relations.delete_relation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_relation(id, request_options=request_options)
        return _response.data

    async def update_relation(
        self,
        id: int,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        collection_many: typing.Optional[str] = OMIT,
        collection_one: typing.Optional[str] = OMIT,
        field_many: typing.Optional[str] = OMIT,
        field_one: typing.Optional[str] = OMIT,
        junction_field: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateRelationResponse:
        """
        Update an existing relation

        Parameters
        ----------
        id : int
            Index

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        collection_many : typing.Optional[str]
            Collection that has the field that holds the foreign key.

        collection_one : typing.Optional[str]
            Collection on the _one_ side of the relationship.

        field_many : typing.Optional[str]
            Foreign key. Field that holds the primary key of the related collection.

        field_one : typing.Optional[str]
            Alias column that serves as the _one_ side of the relationship.

        junction_field : typing.Optional[str]
            Field on the junction table that holds the primary key of the related collection.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateRelationResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.relations.update_relation(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_relation(
            id,
            fields=fields,
            meta=meta,
            collection_many=collection_many,
            collection_one=collection_one,
            field_many=field_many,
            field_one=field_one,
            junction_field=junction_field,
            request_options=request_options,
        )
        return _response.data
