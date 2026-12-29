

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.asset_group import AssetGroup
from ..types.collection import Collection
from ..types.prisma_collection_view import PrismaCollectionView
from .raw_client import AsyncRawCollectionsClient, RawCollectionsClient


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

    def get_collection_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Collection:
        """
        Returns all details of a Collection.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 8/sec
        * Burst Rate: 8/sec


        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.get_collection_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_collection_by_id(id, request_options=request_options)
        return _response.data

    def update_collection_by_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collection:
        """
        Update Collection or Asset Groups details.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id_ : str
            Collection Id

        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.update_collection_by_id(
            id_="id",
        )
        """
        _response = self._raw_client.update_collection_by_id(
            id_,
            id=id,
            name=name,
            description=description,
            created_by=created_by,
            last_modified_by=last_modified_by,
            created_ts=created_ts,
            last_modified_ts=last_modified_ts,
            asset_groups=asset_groups,
            request_options=request_options,
        )
        return _response.data

    def delete_collection_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Deletes a Collection with the specified ID.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : str
            Collection Id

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
        client.collections.delete_collection_by_id(
            id="id",
        )
        """
        _response = self._raw_client.delete_collection_by_id(id, request_options=request_options)
        return _response.data

    def get_all_collections(
        self,
        *,
        exclude_asset_group: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        next_page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrismaCollectionView:
        """
        Returns all Collections in a paginated format, sorted by ID desc.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 4/sec
        * Burst Rate: 4/sec

        Parameters
        ----------
        exclude_asset_group : typing.Optional[bool]
            Exclude AssetGroup from response.

        page_size : typing.Optional[int]
            Number of records per page. Default is 50 and max is 500.

        order_by : typing.Optional[str]
            Order by records based of ID, NAME, LAST_MODIFIED_TS.

        next_page_token : typing.Optional[str]
            Token to fetch next page  Collections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrismaCollectionView
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.get_all_collections()
        """
        _response = self._raw_client.get_all_collections(
            exclude_asset_group=exclude_asset_group,
            page_size=page_size,
            order_by=order_by,
            next_page_token=next_page_token,
            request_options=request_options,
        )
        return _response.data

    def create_collection(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collection:
        """
        Create a new Collection comprising of Asset Group Types. You can use '*' to include all Ids for a given assetGroupType.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        from fern import AssetGroup, FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
        )
        client.collections.create_collection(
            name="test-collection",
            description="test description",
            asset_groups=AssetGroup(
                account_group_ids=["ag1", "ag2"],
                account_ids=["*"],
                repository_ids=["r1", "r2"],
            ),
        )
        """
        _response = self._raw_client.create_collection(
            id=id,
            name=name,
            description=description,
            created_by=created_by,
            last_modified_by=last_modified_by,
            created_ts=created_ts,
            last_modified_ts=last_modified_ts,
            asset_groups=asset_groups,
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

    async def get_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Collection:
        """
        Returns all details of a Collection.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 8/sec
        * Burst Rate: 8/sec


        Parameters
        ----------
        id : str
            Collection Id

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.get_collection_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_collection_by_id(id, request_options=request_options)
        return _response.data

    async def update_collection_by_id(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collection:
        """
        Update Collection or Asset Groups details.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id_ : str
            Collection Id

        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.update_collection_by_id(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_collection_by_id(
            id_,
            id=id,
            name=name,
            description=description,
            created_by=created_by,
            last_modified_by=last_modified_by,
            created_ts=created_ts,
            last_modified_ts=last_modified_ts,
            asset_groups=asset_groups,
            request_options=request_options,
        )
        return _response.data

    async def delete_collection_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Deletes a Collection with the specified ID.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : str
            Collection Id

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
            await client.collections.delete_collection_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_collection_by_id(id, request_options=request_options)
        return _response.data

    async def get_all_collections(
        self,
        *,
        exclude_asset_group: typing.Optional[bool] = None,
        page_size: typing.Optional[int] = None,
        order_by: typing.Optional[str] = None,
        next_page_token: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PrismaCollectionView:
        """
        Returns all Collections in a paginated format, sorted by ID desc.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        #### Rate Limits ####
        * Request rate limit: 4/sec
        * Burst Rate: 4/sec

        Parameters
        ----------
        exclude_asset_group : typing.Optional[bool]
            Exclude AssetGroup from response.

        page_size : typing.Optional[int]
            Number of records per page. Default is 50 and max is 500.

        order_by : typing.Optional[str]
            Order by records based of ID, NAME, LAST_MODIFIED_TS.

        next_page_token : typing.Optional[str]
            Token to fetch next page  Collections.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PrismaCollectionView
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.get_all_collections()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_collections(
            exclude_asset_group=exclude_asset_group,
            page_size=page_size,
            order_by=order_by,
            next_page_token=next_page_token,
            request_options=request_options,
        )
        return _response.data

    async def create_collection(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        created_by: typing.Optional[str] = OMIT,
        last_modified_by: typing.Optional[str] = OMIT,
        created_ts: typing.Optional[int] = OMIT,
        last_modified_ts: typing.Optional[int] = OMIT,
        asset_groups: typing.Optional[AssetGroup] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Collection:
        """
        Create a new Collection comprising of Asset Group Types. You can use '*' to include all Ids for a given assetGroupType.
        :::info
        This endpoint is available on the Prisma Cloud Darwin release only.
        :::

        Parameters
        ----------
        id : typing.Optional[str]
            Collection id

        name : typing.Optional[str]
            Collection name

        description : typing.Optional[str]
            Collection description

        created_by : typing.Optional[str]
            User who created the collection

        last_modified_by : typing.Optional[str]
            User who last updated the collection

        created_ts : typing.Optional[int]
            Collection created date

        last_modified_ts : typing.Optional[int]
            Collection last updated date

        asset_groups : typing.Optional[AssetGroup]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Collection
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AssetGroup, AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
        )


        async def main() -> None:
            await client.collections.create_collection(
                name="test-collection",
                description="test description",
                asset_groups=AssetGroup(
                    account_group_ids=["ag1", "ag2"],
                    account_ids=["*"],
                    repository_ids=["r1", "r2"],
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_collection(
            id=id,
            name=name,
            description=description,
            created_by=created_by,
            last_modified_by=last_modified_by,
            created_ts=created_ts,
            last_modified_ts=last_modified_ts,
            asset_groups=asset_groups,
            request_options=request_options,
        )
        return _response.data
