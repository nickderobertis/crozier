

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.item import Item
from .raw_client import AsyncRawItemsClient, RawItemsClient
from .types.get_portfolios_id_items_request_status import GetPortfoliosIdItemsRequestStatus
from .types.get_portfolios_id_items_response import GetPortfoliosIdItemsResponse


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

    def get_all_items_in_a_portfolio(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetPortfoliosIdItemsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPortfoliosIdItemsResponse:
        """
        Get all items in the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of items per page

        status : typing.Optional[GetPortfoliosIdItemsRequestStatus]
            Filter by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPortfoliosIdItemsResponse
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.items.get_all_items_in_a_portfolio(
            id="id",
        )
        """
        _response = self._raw_client.get_all_items_in_a_portfolio(
            id, page=page, limit=limit, status=status, request_options=request_options
        )
        return _response.data

    def create_a_new_item_in_a_portfolio(
        self, id: str, *, request: Item, request_options: typing.Optional[RequestOptions] = None
    ) -> Item:
        """
        Create a new item in the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        request : Item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Item created successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.items.create_a_new_item_in_a_portfolio(
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_a_new_item_in_a_portfolio(
            id, request=request, request_options=request_options
        )
        return _response.data

    def get_an_item_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Item:
        """
        Get an item by its unique identifier

        Parameters
        ----------
        id : str
            Item ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.items.get_an_item_by_id(
            id="id",
        )
        """
        _response = self._raw_client.get_an_item_by_id(id, request_options=request_options)
        return _response.data

    def update_an_item(
        self, id: str, *, request: Item, request_options: typing.Optional[RequestOptions] = None
    ) -> Item:
        """
        Update an item with the provided data

        Parameters
        ----------
        id : str
            Item ID

        request : Item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Item updated successfully

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.items.update_an_item(
            id="id",
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_an_item(id, request=request, request_options=request_options)
        return _response.data

    def delete_an_item(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an item by its unique identifier

        Parameters
        ----------
        id : str
            Item ID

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
        client.items.delete_an_item(
            id="id",
        )
        """
        _response = self._raw_client.delete_an_item(id, request_options=request_options)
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

    async def get_all_items_in_a_portfolio(
        self,
        id: str,
        *,
        page: typing.Optional[int] = None,
        limit: typing.Optional[int] = None,
        status: typing.Optional[GetPortfoliosIdItemsRequestStatus] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPortfoliosIdItemsResponse:
        """
        Get all items in the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        page : typing.Optional[int]
            Page number

        limit : typing.Optional[int]
            Number of items per page

        status : typing.Optional[GetPortfoliosIdItemsRequestStatus]
            Filter by status

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPortfoliosIdItemsResponse
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.items.get_all_items_in_a_portfolio(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_items_in_a_portfolio(
            id, page=page, limit=limit, status=status, request_options=request_options
        )
        return _response.data

    async def create_a_new_item_in_a_portfolio(
        self, id: str, *, request: Item, request_options: typing.Optional[RequestOptions] = None
    ) -> Item:
        """
        Create a new item in the specified portfolio

        Parameters
        ----------
        id : str
            Portfolio ID

        request : Item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Item created successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.items.create_a_new_item_in_a_portfolio(
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_a_new_item_in_a_portfolio(
            id, request=request, request_options=request_options
        )
        return _response.data

    async def get_an_item_by_id(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Item:
        """
        Get an item by its unique identifier

        Parameters
        ----------
        id : str
            Item ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.items.get_an_item_by_id(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_an_item_by_id(id, request_options=request_options)
        return _response.data

    async def update_an_item(
        self, id: str, *, request: Item, request_options: typing.Optional[RequestOptions] = None
    ) -> Item:
        """
        Update an item with the provided data

        Parameters
        ----------
        id : str
            Item ID

        request : Item

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Item
            Item updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.items.update_an_item(
                id="id",
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_an_item(id, request=request, request_options=request_options)
        return _response.data

    async def delete_an_item(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete an item by its unique identifier

        Parameters
        ----------
        id : str
            Item ID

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
            await client.items.delete_an_item(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_an_item(id, request_options=request_options)
        return _response.data
