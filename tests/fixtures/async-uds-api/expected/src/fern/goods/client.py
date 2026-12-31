

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.goods_data import GoodsData
from ..types.goods_detailed import GoodsDetailed
from .raw_client import AsyncRawGoodsClient, RawGoodsClient
from .types.get_goods_response import GetGoodsResponse


OMIT = typing.cast(typing.Any, ...)


class GoodsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawGoodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawGoodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawGoodsClient
        """
        return self._raw_client

    def list_of_items_categories(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        node_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetGoodsResponse:
        """
        List of items

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        node_id : typing.Optional[int]
            Filter items by category ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGoodsResponse
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.list_of_items_categories()
        """
        _response = self._raw_client.list_of_items_categories(
            max=max, offset=offset, node_id=node_id, request_options=request_options
        )
        return _response.data

    def create_item_category(
        self,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        Creation of an item or category in UDS. After successful creation, the item will be displayed in the UDS, and the ID of the created category can be used to specify 'nodeId' when creating other items, as well as to get a list of products.

        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.
        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * You can create a subcategory within a category (three levels of nesting are allowed).
        * You can create 20 categories in the main list, 20 subcategories for each category and 20 subcategories for each subcategory.
        * To create an item without category, specify the value `null` in the` nodeId` field.
        * To create an item without quantity limit, send the value `null` in the` inStock` field.

        ### Errors
        |Status|Error code|Description|
        |--- |--- |--- |
        | `400` |badRequest|Validation errors occurred. Refer to the `errors` field for detailed error information.
        | `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed|
        | `400` |goods.limitIsReached|Quantity limit exceeded|
        | `401` |unauthorized|API key or company id are incorrect.

        Parameters
        ----------
        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        from fern import FernApi, GoodsData_Category

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.create_item_category(
            name="name",
            data=GoodsData_Category(),
        )
        """
        _response = self._raw_client.create_item_category(
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    def get_item_category_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsDetailed:
        """
        Get item/category information by ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.get_item_category_information(
            id=1000000,
        )
        """
        _response = self._raw_client.get_item_category_information(id, request_options=request_options)
        return _response.data

    def update_item_category(
        self,
        id_: int,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`; n* Moving a category into another category is not allowed;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `400` | goods.limitIsReached|Quantity limit exceeded

        Parameters
        ----------
        id_ : int
            Object ID.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        from fern import FernApi, GoodsData_Category

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.update_item_category(
            id_=1000000,
            name="name",
            data=GoodsData_Category(),
        )
        """
        _response = self._raw_client.update_item_category(
            id_,
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    def delete_item_category(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete item/category by its ID

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.delete_item_category(
            id=1000000,
        )
        """
        _response = self._raw_client.delete_item_category(id, request_options=request_options)
        return _response.data

    def get_item_category_information_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsDetailed:
        """
        Get item/category information by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.get_item_category_information_by_external_identifier(
            external_id="externalId",
        )
        """
        _response = self._raw_client.get_item_category_information_by_external_identifier(
            external_id, request_options=request_options
        )
        return _response.data

    def update_item_category_by_external_identifier(
        self,
        external_id_: str,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `404` | notFound| Item with this external identifier not found

        Parameters
        ----------
        external_id_ : str
            Object external identifier.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        from fern import FernApi, GoodsData_Category

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.update_item_category_by_external_identifier(
            external_id_="externalId",
            name="name",
            data=GoodsData_Category(),
        )
        """
        _response = self._raw_client.update_item_category_by_external_identifier(
            external_id_,
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    def delete_item_category_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete item/category by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.goods.delete_item_category_by_external_identifier(
            external_id="externalId",
        )
        """
        _response = self._raw_client.delete_item_category_by_external_identifier(
            external_id, request_options=request_options
        )
        return _response.data


class AsyncGoodsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawGoodsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawGoodsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawGoodsClient
        """
        return self._raw_client

    async def list_of_items_categories(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        node_id: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetGoodsResponse:
        """
        List of items

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        node_id : typing.Optional[int]
            Filter items by category ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetGoodsResponse
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.list_of_items_categories()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_of_items_categories(
            max=max, offset=offset, node_id=node_id, request_options=request_options
        )
        return _response.data

    async def create_item_category(
        self,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        Creation of an item or category in UDS. After successful creation, the item will be displayed in the UDS, and the ID of the created category can be used to specify 'nodeId' when creating other items, as well as to get a list of products.

        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.
        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * You can create a subcategory within a category (three levels of nesting are allowed).
        * You can create 20 categories in the main list, 20 subcategories for each category and 20 subcategories for each subcategory.
        * To create an item without category, specify the value `null` in the` nodeId` field.
        * To create an item without quantity limit, send the value `null` in the` inStock` field.

        ### Errors
        |Status|Error code|Description|
        |--- |--- |--- |
        | `400` |badRequest|Validation errors occurred. Refer to the `errors` field for detailed error information.
        | `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed|
        | `400` |goods.limitIsReached|Quantity limit exceeded|
        | `401` |unauthorized|API key or company id are incorrect.

        Parameters
        ----------
        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GoodsData_Category

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.create_item_category(
                name="name",
                data=GoodsData_Category(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_item_category(
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    async def get_item_category_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsDetailed:
        """
        Get item/category information by ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.get_item_category_information(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_category_information(id, request_options=request_options)
        return _response.data

    async def update_item_category(
        self,
        id_: int,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`; n* Moving a category into another category is not allowed;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `400` | goods.limitIsReached|Quantity limit exceeded

        Parameters
        ----------
        id_ : int
            Object ID.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GoodsData_Category

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.update_item_category(
                id_=1000000,
                name="name",
                data=GoodsData_Category(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_item_category(
            id_,
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    async def delete_item_category(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete item/category by its ID

        Parameters
        ----------
        id : int
            Object ID.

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
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.delete_item_category(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_category(id, request_options=request_options)
        return _response.data

    async def get_item_category_information_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GoodsDetailed:
        """
        Get item/category information by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.get_item_category_information_by_external_identifier(
                external_id="externalId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_item_category_information_by_external_identifier(
            external_id, request_options=request_options
        )
        return _response.data

    async def update_item_category_by_external_identifier(
        self,
        external_id_: str,
        *,
        name: str,
        data: GoodsData,
        id: typing.Optional[int] = OMIT,
        node_id: typing.Optional[int] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        date_created: typing.Optional[dt.datetime] = OMIT,
        hidden: typing.Optional[bool] = OMIT,
        blocked: typing.Optional[bool] = OMIT,
        image_urls: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GoodsDetailed:
        """
        ### Key aspects
        * The type of the edited object is indicated in the `data.type` field.

        3 values allowed:
        - `CATEGORY` - to create a category;
        - `ITEM` - to create an item;
        - `VARYING_ITEM` - to create an item with options;
        * To move an item to another category, specify the category ID in `nodeId`;
        * For an item to become uncategorized, specify the value `null` in the` nodeId` field.

        ### Errors
        Status|Error code|Description
        --- |--- |---
         `400` | goods.nodeIndex.invalid| Specification of the identifier `nodeId` to create a category is not allowed
         `404` | notFound| Item with this external identifier not found

        Parameters
        ----------
        external_id_ : str
            Object external identifier.

        name : str
            Goods name.

        data : GoodsData

        id : typing.Optional[int]
            Goods ID in the UDS.

        node_id : typing.Optional[int]
            ID of the category in which the item is included.

        external_id : typing.Optional[str]
            External goods identifier.

        date_created : typing.Optional[dt.datetime]
            Date item created.

        hidden : typing.Optional[bool]
            Is the goods hidden.

        blocked : typing.Optional[bool]
            Is the goods blocked.

        image_urls : typing.Optional[typing.Sequence[str]]
            Array of links to item image.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GoodsDetailed
            OK.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, GoodsData_Category

        client = AsyncFernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.update_item_category_by_external_identifier(
                external_id_="externalId",
                name="name",
                data=GoodsData_Category(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_item_category_by_external_identifier(
            external_id_,
            name=name,
            data=data,
            id=id,
            node_id=node_id,
            external_id=external_id,
            date_created=date_created,
            hidden=hidden,
            blocked=blocked,
            image_urls=image_urls,
            request_options=request_options,
        )
        return _response.data

    async def delete_item_category_by_external_identifier(
        self, external_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Delete item/category by external identifier.

        Parameters
        ----------
        external_id : str
            Object external identifier.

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
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.goods.delete_item_category_by_external_identifier(
                external_id="externalId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_item_category_by_external_identifier(
            external_id, request_options=request_options
        )
        return _response.data
