

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.items_demo_collection_user_created import ItemsDemoCollectionUserCreated
from ..types.items_demo_collection_user_updated import ItemsDemoCollectionUserUpdated
from .raw_client import AsyncRawItemsClient, RawItemsClient
from .types.create_items_demo_collection_request_body import CreateItemsDemoCollectionRequestBody
from .types.create_items_demo_collection_response import CreateItemsDemoCollectionResponse
from .types.create_items_directus_sync_id_map_request_body import CreateItemsDirectusSyncIdMapRequestBody
from .types.create_items_directus_sync_id_map_response import CreateItemsDirectusSyncIdMapResponse
from .types.delete_single_items_demo_collection_request_id import DeleteSingleItemsDemoCollectionRequestId
from .types.delete_single_items_directus_sync_id_map_request_id import DeleteSingleItemsDirectusSyncIdMapRequestId
from .types.read_items_demo_collection_response import ReadItemsDemoCollectionResponse
from .types.read_items_directus_sync_id_map_response import ReadItemsDirectusSyncIdMapResponse
from .types.read_single_items_demo_collection_request_id import ReadSingleItemsDemoCollectionRequestId
from .types.read_single_items_demo_collection_response import ReadSingleItemsDemoCollectionResponse
from .types.read_single_items_directus_sync_id_map_request_id import ReadSingleItemsDirectusSyncIdMapRequestId
from .types.read_single_items_directus_sync_id_map_response import ReadSingleItemsDirectusSyncIdMapResponse
from .types.update_items_demo_collection_request_body import UpdateItemsDemoCollectionRequestBody
from .types.update_items_demo_collection_response import UpdateItemsDemoCollectionResponse
from .types.update_items_directus_sync_id_map_request_body import UpdateItemsDirectusSyncIdMapRequestBody
from .types.update_items_directus_sync_id_map_response import UpdateItemsDirectusSyncIdMapResponse
from .types.update_single_items_demo_collection_request_id import UpdateSingleItemsDemoCollectionRequestId
from .types.update_single_items_demo_collection_response import UpdateSingleItemsDemoCollectionResponse
from .types.update_single_items_directus_sync_id_map_request_id import UpdateSingleItemsDirectusSyncIdMapRequestId
from .types.update_single_items_directus_sync_id_map_response import UpdateSingleItemsDirectusSyncIdMapResponse


OMIT = typing.cast(typing.Any, ...)


class ItemsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawItemsClient
        """
        return self._raw_client

    def read_items_demo_collection(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadItemsDemoCollectionResponse:
        """
        List the demo_collection items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.read_items_demo_collection()
        """
        _response = self._raw_client.read_items_demo_collection(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_items_demo_collection(
        self,
        *,
        request: CreateItemsDemoCollectionRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateItemsDemoCollectionResponse:
        """
        Create a new demo_collection item.

        Parameters
        ----------
        request : CreateItemsDemoCollectionRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi, ItemsDemoCollection

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.create_items_demo_collection(
            request=[ItemsDemoCollection()],
        )
        """
        _response = self._raw_client.create_items_demo_collection(
            request=request, meta=meta, request_options=request_options
        )
        return _response.data

    def delete_items_demo_collection(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing demo_collection items.

        Parameters
        ----------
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
        client.items.delete_items_demo_collection()
        """
        _response = self._raw_client.delete_items_demo_collection(request_options=request_options)
        return _response.data

    def update_items_demo_collection(
        self,
        *,
        request: UpdateItemsDemoCollectionRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateItemsDemoCollectionResponse:
        """
        Update multiple demo_collection items at the same time.

        Parameters
        ----------
        request : UpdateItemsDemoCollectionRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi, ItemsDemoCollection

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.update_items_demo_collection(
            request=[ItemsDemoCollection()],
        )
        """
        _response = self._raw_client.update_items_demo_collection(
            request=request,
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def read_single_items_demo_collection(
        self,
        id: ReadSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadSingleItemsDemoCollectionResponse:
        """
        Retrieve a single demo_collection item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadSingleItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.read_single_items_demo_collection(
            id=1,
        )
        """
        _response = self._raw_client.read_single_items_demo_collection(
            id, fields=fields, meta=meta, version=version, request_options=request_options
        )
        return _response.data

    def delete_single_items_demo_collection(
        self, id: DeleteSingleItemsDemoCollectionRequestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing demo_collection item.

        Parameters
        ----------
        id : DeleteSingleItemsDemoCollectionRequestId
            Index of the item.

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
        client.items.delete_single_items_demo_collection(
            id=1,
        )
        """
        _response = self._raw_client.delete_single_items_demo_collection(id, request_options=request_options)
        return _response.data

    def update_single_items_demo_collection(
        self,
        id_: UpdateSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[str] = OMIT,
        user_created: typing.Optional[ItemsDemoCollectionUserCreated] = OMIT,
        date_created: typing.Optional[str] = OMIT,
        user_updated: typing.Optional[ItemsDemoCollectionUserUpdated] = OMIT,
        date_updated: typing.Optional[str] = OMIT,
        demo1: typing.Optional[str] = OMIT,
        demo2: typing.Optional[str] = OMIT,
        demo3: typing.Optional[str] = OMIT,
        demo4: typing.Optional[str] = OMIT,
        demo5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSingleItemsDemoCollectionResponse:
        """
        Update an existing demo_collection item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        status : typing.Optional[str]

        user_created : typing.Optional[ItemsDemoCollectionUserCreated]

        date_created : typing.Optional[str]

        user_updated : typing.Optional[ItemsDemoCollectionUserUpdated]

        date_updated : typing.Optional[str]

        demo1 : typing.Optional[str]

        demo2 : typing.Optional[str]

        demo3 : typing.Optional[str]

        demo4 : typing.Optional[str]

        demo5 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSingleItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.update_single_items_demo_collection(
            id_=1,
        )
        """
        _response = self._raw_client.update_single_items_demo_collection(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            status=status,
            user_created=user_created,
            date_created=date_created,
            user_updated=user_updated,
            date_updated=date_updated,
            demo1=demo1,
            demo2=demo2,
            demo3=demo3,
            demo4=demo4,
            demo5=demo5,
            request_options=request_options,
        )
        return _response.data

    def read_items_directus_sync_id_map(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadItemsDirectusSyncIdMapResponse:
        """
        List the directus_sync_id_map items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.read_items_directus_sync_id_map()
        """
        _response = self._raw_client.read_items_directus_sync_id_map(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def create_items_directus_sync_id_map(
        self,
        *,
        request: CreateItemsDirectusSyncIdMapRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateItemsDirectusSyncIdMapResponse:
        """
        Create a new directus_sync_id_map item.

        Parameters
        ----------
        request : CreateItemsDirectusSyncIdMapRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        from fern import FernApi, ItemsDirectusSyncIdMap

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.create_items_directus_sync_id_map(
            request=[
                ItemsDirectusSyncIdMap(
                    table="table",
                    sync_id="sync_id",
                    local_id="local_id",
                )
            ],
        )
        """
        _response = self._raw_client.create_items_directus_sync_id_map(
            request=request, meta=meta, request_options=request_options
        )
        return _response.data

    def delete_items_directus_sync_id_map(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing directus_sync_id_map items.

        Parameters
        ----------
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
        client.items.delete_items_directus_sync_id_map()
        """
        _response = self._raw_client.delete_items_directus_sync_id_map(request_options=request_options)
        return _response.data

    def update_items_directus_sync_id_map(
        self,
        *,
        request: UpdateItemsDirectusSyncIdMapRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateItemsDirectusSyncIdMapResponse:
        """
        Update multiple directus_sync_id_map items at the same time.

        Parameters
        ----------
        request : UpdateItemsDirectusSyncIdMapRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        from fern import FernApi, ItemsDirectusSyncIdMap

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.update_items_directus_sync_id_map(
            request=[
                ItemsDirectusSyncIdMap(
                    table="table",
                    sync_id="sync_id",
                    local_id="local_id",
                )
            ],
        )
        """
        _response = self._raw_client.update_items_directus_sync_id_map(
            request=request,
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    def read_single_items_directus_sync_id_map(
        self,
        id: ReadSingleItemsDirectusSyncIdMapRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadSingleItemsDirectusSyncIdMapResponse:
        """
        Retrieve a single directus_sync_id_map item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadSingleItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.read_single_items_directus_sync_id_map(
            id=1,
        )
        """
        _response = self._raw_client.read_single_items_directus_sync_id_map(
            id, fields=fields, meta=meta, version=version, request_options=request_options
        )
        return _response.data

    def delete_single_items_directus_sync_id_map(
        self,
        id: DeleteSingleItemsDirectusSyncIdMapRequestId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an existing directus_sync_id_map item.

        Parameters
        ----------
        id : DeleteSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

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
        client.items.delete_single_items_directus_sync_id_map(
            id=1,
        )
        """
        _response = self._raw_client.delete_single_items_directus_sync_id_map(id, request_options=request_options)
        return _response.data

    def update_single_items_directus_sync_id_map(
        self,
        id_: UpdateSingleItemsDirectusSyncIdMapRequestId,
        *,
        table: str,
        sync_id: str,
        local_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSingleItemsDirectusSyncIdMapResponse:
        """
        Update an existing directus_sync_id_map item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        table : str

        sync_id : str

        local_id : str

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSingleItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.items.update_single_items_directus_sync_id_map(
            id_=1,
            table="table",
            sync_id="sync_id",
            local_id="local_id",
        )
        """
        _response = self._raw_client.update_single_items_directus_sync_id_map(
            id_,
            table=table,
            sync_id=sync_id,
            local_id=local_id,
            fields=fields,
            meta=meta,
            id=id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data


class AsyncItemsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawItemsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawItemsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawItemsClient
        """
        return self._raw_client

    async def read_items_demo_collection(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadItemsDemoCollectionResponse:
        """
        List the demo_collection items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.read_items_demo_collection()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_items_demo_collection(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_items_demo_collection(
        self,
        *,
        request: CreateItemsDemoCollectionRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateItemsDemoCollectionResponse:
        """
        Create a new demo_collection item.

        Parameters
        ----------
        request : CreateItemsDemoCollectionRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ItemsDemoCollection

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.create_items_demo_collection(
                request=[ItemsDemoCollection()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_items_demo_collection(
            request=request, meta=meta, request_options=request_options
        )
        return _response.data

    async def delete_items_demo_collection(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete multiple existing demo_collection items.

        Parameters
        ----------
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
            await client.items.delete_items_demo_collection()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_items_demo_collection(request_options=request_options)
        return _response.data

    async def update_items_demo_collection(
        self,
        *,
        request: UpdateItemsDemoCollectionRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateItemsDemoCollectionResponse:
        """
        Update multiple demo_collection items at the same time.

        Parameters
        ----------
        request : UpdateItemsDemoCollectionRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ItemsDemoCollection

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.update_items_demo_collection(
                request=[ItemsDemoCollection()],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_items_demo_collection(
            request=request,
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def read_single_items_demo_collection(
        self,
        id: ReadSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadSingleItemsDemoCollectionResponse:
        """
        Retrieve a single demo_collection item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadSingleItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.read_single_items_demo_collection(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_single_items_demo_collection(
            id, fields=fields, meta=meta, version=version, request_options=request_options
        )
        return _response.data

    async def delete_single_items_demo_collection(
        self, id: DeleteSingleItemsDemoCollectionRequestId, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete an existing demo_collection item.

        Parameters
        ----------
        id : DeleteSingleItemsDemoCollectionRequestId
            Index of the item.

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
            await client.items.delete_single_items_demo_collection(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_single_items_demo_collection(id, request_options=request_options)
        return _response.data

    async def update_single_items_demo_collection(
        self,
        id_: UpdateSingleItemsDemoCollectionRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        status: typing.Optional[str] = OMIT,
        user_created: typing.Optional[ItemsDemoCollectionUserCreated] = OMIT,
        date_created: typing.Optional[str] = OMIT,
        user_updated: typing.Optional[ItemsDemoCollectionUserUpdated] = OMIT,
        date_updated: typing.Optional[str] = OMIT,
        demo1: typing.Optional[str] = OMIT,
        demo2: typing.Optional[str] = OMIT,
        demo3: typing.Optional[str] = OMIT,
        demo4: typing.Optional[str] = OMIT,
        demo5: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSingleItemsDemoCollectionResponse:
        """
        Update an existing demo_collection item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDemoCollectionRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        status : typing.Optional[str]

        user_created : typing.Optional[ItemsDemoCollectionUserCreated]

        date_created : typing.Optional[str]

        user_updated : typing.Optional[ItemsDemoCollectionUserUpdated]

        date_updated : typing.Optional[str]

        demo1 : typing.Optional[str]

        demo2 : typing.Optional[str]

        demo3 : typing.Optional[str]

        demo4 : typing.Optional[str]

        demo5 : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSingleItemsDemoCollectionResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.update_single_items_demo_collection(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_single_items_demo_collection(
            id_,
            fields=fields,
            meta=meta,
            id=id,
            status=status,
            user_created=user_created,
            date_created=date_created,
            user_updated=user_updated,
            date_updated=date_updated,
            demo1=demo1,
            demo2=demo2,
            demo3=demo3,
            demo4=demo4,
            demo5=demo5,
            request_options=request_options,
        )
        return _response.data

    async def read_items_directus_sync_id_map(
        self,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadItemsDirectusSyncIdMapResponse:
        """
        List the directus_sync_id_map items.

        Parameters
        ----------
        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.read_items_directus_sync_id_map()


        asyncio.run(main())
        """
        _response = await self._raw_client.read_items_directus_sync_id_map(
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def create_items_directus_sync_id_map(
        self,
        *,
        request: CreateItemsDirectusSyncIdMapRequestBody,
        meta: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateItemsDirectusSyncIdMapResponse:
        """
        Create a new directus_sync_id_map item.

        Parameters
        ----------
        request : CreateItemsDirectusSyncIdMapRequestBody

        meta : typing.Optional[str]
            What metadata to return in the response.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ItemsDirectusSyncIdMap

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.create_items_directus_sync_id_map(
                request=[
                    ItemsDirectusSyncIdMap(
                        table="table",
                        sync_id="sync_id",
                        local_id="local_id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_items_directus_sync_id_map(
            request=request, meta=meta, request_options=request_options
        )
        return _response.data

    async def delete_items_directus_sync_id_map(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete multiple existing directus_sync_id_map items.

        Parameters
        ----------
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
            await client.items.delete_items_directus_sync_id_map()


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_items_directus_sync_id_map(request_options=request_options)
        return _response.data

    async def update_items_directus_sync_id_map(
        self,
        *,
        request: UpdateItemsDirectusSyncIdMapRequestBody,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        limit: typing.Optional[int] = None,
        meta: typing.Optional[str] = None,
        offset: typing.Optional[int] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[str] = None,
        search: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateItemsDirectusSyncIdMapResponse:
        """
        Update multiple directus_sync_id_map items at the same time.

        Parameters
        ----------
        request : UpdateItemsDirectusSyncIdMapRequestBody

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        limit : typing.Optional[int]
            A limit on the number of objects that are returned.

        meta : typing.Optional[str]
            What metadata to return in the response.

        offset : typing.Optional[int]
            How many items to skip when fetching data.

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            How to sort the returned items. `sort` is a CSV of fields used to sort the fetched items. Sorting defaults to ascending (ASC) order but a minus sign (` - `) can be used to reverse this to descending (DESC) order. Fields are prioritized by their order in the CSV. You can also use a ` ? ` to sort randomly.

        filter : typing.Optional[str]
            Select items in collection by given conditions.

        search : typing.Optional[str]
            Filter by items that contain the given search query in one of their fields.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ItemsDirectusSyncIdMap

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.update_items_directus_sync_id_map(
                request=[
                    ItemsDirectusSyncIdMap(
                        table="table",
                        sync_id="sync_id",
                        local_id="local_id",
                    )
                ],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_items_directus_sync_id_map(
            request=request,
            fields=fields,
            limit=limit,
            meta=meta,
            offset=offset,
            sort=sort,
            filter=filter,
            search=search,
            request_options=request_options,
        )
        return _response.data

    async def read_single_items_directus_sync_id_map(
        self,
        id: ReadSingleItemsDirectusSyncIdMapRequestId,
        *,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        version: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ReadSingleItemsDirectusSyncIdMapResponse:
        """
        Retrieve a single directus_sync_id_map item by unique identifier.

        Parameters
        ----------
        id : ReadSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        version : typing.Optional[str]
            Retrieve an item's state from a specific Content Version. The value corresponds to the "key" of the Content Version.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ReadSingleItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.read_single_items_directus_sync_id_map(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.read_single_items_directus_sync_id_map(
            id, fields=fields, meta=meta, version=version, request_options=request_options
        )
        return _response.data

    async def delete_single_items_directus_sync_id_map(
        self,
        id: DeleteSingleItemsDirectusSyncIdMapRequestId,
        *,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Delete an existing directus_sync_id_map item.

        Parameters
        ----------
        id : DeleteSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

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
            await client.items.delete_single_items_directus_sync_id_map(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_single_items_directus_sync_id_map(id, request_options=request_options)
        return _response.data

    async def update_single_items_directus_sync_id_map(
        self,
        id_: UpdateSingleItemsDirectusSyncIdMapRequestId,
        *,
        table: str,
        sync_id: str,
        local_id: str,
        fields: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        meta: typing.Optional[str] = None,
        id: typing.Optional[int] = OMIT,
        created_at: typing.Optional[dt.datetime] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateSingleItemsDirectusSyncIdMapResponse:
        """
        Update an existing directus_sync_id_map item.

        Parameters
        ----------
        id_ : UpdateSingleItemsDirectusSyncIdMapRequestId
            Index of the item.

        table : str

        sync_id : str

        local_id : str

        fields : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Control what fields are being returned in the object.

        meta : typing.Optional[str]
            What metadata to return in the response.

        id : typing.Optional[int]

        created_at : typing.Optional[dt.datetime]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateSingleItemsDirectusSyncIdMapResponse
            Successful request

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.items.update_single_items_directus_sync_id_map(
                id_=1,
                table="table",
                sync_id="sync_id",
                local_id="local_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_single_items_directus_sync_id_map(
            id_,
            table=table,
            sync_id=sync_id,
            local_id=local_id,
            fields=fields,
            meta=meta,
            id=id,
            created_at=created_at,
            request_options=request_options,
        )
        return _response.data
