

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.number_order import NumberOrder
from ..types.page_number_order import PageNumberOrder
from ..types.resource_id import ResourceId
from .raw_client import AsyncRawOrdersClient, RawOrdersClient


OMIT = typing.cast(typing.Any, ...)


class OrdersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawOrdersClient
        """
        return self._raw_client

    def find_orders(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        status: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageNumberOrder:
        """
        Searches for account orders

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        status : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by order status, accepts multiple values in comma separated string, available values: [PROCESSING, FINISHED, PAYMENT_ERROR, VOID, WAIT_FOR_PAYMENT, PARTIALLY_ADJUSTED, ADJUSTED]

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageNumberOrder
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.orders.find_orders()
        """
        _response = self._raw_client.find_orders(
            limit=limit,
            offset=offset,
            fields=fields,
            status=status,
            interval_begin=interval_begin,
            interval_end=interval_end,
            request_options=request_options,
        )
        return _response.data

    def order_keywords(
        self,
        *,
        fields: typing.Optional[str] = None,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Purchase keywords. Send a list of available keywords into this API to purchase them using CallFire credits. Make sure the account has enough credits before trying to purchase the keywords. Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.orders.order_keywords()
        """
        _response = self._raw_client.order_keywords(fields=fields, keywords=keywords, request_options=request_options)
        return _response.data

    def order_numbers(
        self,
        *,
        fields: typing.Optional[str] = None,
        city: typing.Optional[str] = OMIT,
        local_count: typing.Optional[int] = OMIT,
        numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        promo: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        toll_free_count: typing.Optional[int] = OMIT,
        zipcode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Purchase numbers. There are many ways to purchase a number. Set either 'tollFreeCount' or 'localCount' along with some querying fields to purchase numbers by bulk query. Set the list of numbers to purchase by list. Available numbers will be purchased using CallFire credits owned by the user. Make sure the account has enough credits before trying to purchase

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        city : typing.Optional[str]
            City of requested numbers

        local_count : typing.Optional[int]
            Total count of local numbers requested

        numbers : typing.Optional[typing.Sequence[str]]
            A list of phone numbers in E.164 format (11-digit) to buy. Example: 12132000384

        prefix : typing.Optional[str]
            Country prefix of requested numbers

        promo : typing.Optional[str]
            ~

        state : typing.Optional[str]
            A two-letter state code of requested numbers

        toll_free_count : typing.Optional[int]
            Total count of toll-free numbers requested

        zipcode : typing.Optional[str]
            A five-digit Zip code of requested numbers

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.orders.order_numbers()
        """
        _response = self._raw_client.order_numbers(
            fields=fields,
            city=city,
            local_count=local_count,
            numbers=numbers,
            prefix=prefix,
            promo=promo,
            state=state,
            toll_free_count=toll_free_count,
            zipcode=zipcode,
            request_options=request_options,
        )
        return _response.data

    def get_order(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> NumberOrder:
        """
        Returns a single NumberOrder instance for a given order id. Order contains information about purchased keywords, local, toll-free numbers

        Parameters
        ----------
        id : int
            An id of an order

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberOrder
            successful operation

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.orders.get_order(
            id=1000000,
        )
        """
        _response = self._raw_client.get_order(id, fields=fields, request_options=request_options)
        return _response.data


class AsyncOrdersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawOrdersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawOrdersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawOrdersClient
        """
        return self._raw_client

    async def find_orders(
        self,
        *,
        limit: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        fields: typing.Optional[str] = None,
        status: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        interval_begin: typing.Optional[int] = None,
        interval_end: typing.Optional[int] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PageNumberOrder:
        """
        Searches for account orders

        Parameters
        ----------
        limit : typing.Optional[int]
            To set the maximum number of records to return in a paged list response. The default is 100

        offset : typing.Optional[int]
            Offset to the start of a given page. The default is 0. Check [pagination](https://developers.callfire.com/docs.html#pagination) page for more information about pagination in CallFire API.

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        status : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Filter by order status, accepts multiple values in comma separated string, available values: [PROCESSING, FINISHED, PAYMENT_ERROR, VOID, WAIT_FOR_PAYMENT, PARTIALLY_ADJUSTED, ADJUSTED]

        interval_begin : typing.Optional[int]
            Start of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        interval_end : typing.Optional[int]
            End of the find time interval, formatted in unix time milliseconds. Example: 1473781817000

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PageNumberOrder
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.orders.find_orders()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_orders(
            limit=limit,
            offset=offset,
            fields=fields,
            status=status,
            interval_begin=interval_begin,
            interval_end=interval_end,
            request_options=request_options,
        )
        return _response.data

    async def order_keywords(
        self,
        *,
        fields: typing.Optional[str] = None,
        keywords: typing.Optional[typing.Sequence[str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Purchase keywords. Send a list of available keywords into this API to purchase them using CallFire credits. Make sure the account has enough credits before trying to purchase the keywords. Keyword should only consist of uppercase and lowercase letters and numbers. Number of characters must be greater than 2, but less than 65.

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        keywords : typing.Optional[typing.Sequence[str]]
            A list of keywords

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.orders.order_keywords()


        asyncio.run(main())
        """
        _response = await self._raw_client.order_keywords(
            fields=fields, keywords=keywords, request_options=request_options
        )
        return _response.data

    async def order_numbers(
        self,
        *,
        fields: typing.Optional[str] = None,
        city: typing.Optional[str] = OMIT,
        local_count: typing.Optional[int] = OMIT,
        numbers: typing.Optional[typing.Sequence[str]] = OMIT,
        prefix: typing.Optional[str] = OMIT,
        promo: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        toll_free_count: typing.Optional[int] = OMIT,
        zipcode: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ResourceId:
        """
        Purchase numbers. There are many ways to purchase a number. Set either 'tollFreeCount' or 'localCount' along with some querying fields to purchase numbers by bulk query. Set the list of numbers to purchase by list. Available numbers will be purchased using CallFire credits owned by the user. Make sure the account has enough credits before trying to purchase

        Parameters
        ----------
        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        city : typing.Optional[str]
            City of requested numbers

        local_count : typing.Optional[int]
            Total count of local numbers requested

        numbers : typing.Optional[typing.Sequence[str]]
            A list of phone numbers in E.164 format (11-digit) to buy. Example: 12132000384

        prefix : typing.Optional[str]
            Country prefix of requested numbers

        promo : typing.Optional[str]
            ~

        state : typing.Optional[str]
            A two-letter state code of requested numbers

        toll_free_count : typing.Optional[int]
            Total count of toll-free numbers requested

        zipcode : typing.Optional[str]
            A five-digit Zip code of requested numbers

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ResourceId
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.orders.order_numbers()


        asyncio.run(main())
        """
        _response = await self._raw_client.order_numbers(
            fields=fields,
            city=city,
            local_count=local_count,
            numbers=numbers,
            prefix=prefix,
            promo=promo,
            state=state,
            toll_free_count=toll_free_count,
            zipcode=zipcode,
            request_options=request_options,
        )
        return _response.data

    async def get_order(
        self, id: int, *, fields: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> NumberOrder:
        """
        Returns a single NumberOrder instance for a given order id. Order contains information about purchased keywords, local, toll-free numbers

        Parameters
        ----------
        id : int
            An id of an order

        fields : typing.Optional[str]
            Limit fields received in response. E.g. fields: id, name or fields items (id, name), see more at [partial response](https://developers.callfire.com/docs.html#partial-response) page.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        NumberOrder
            successful operation

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )


        async def main() -> None:
            await client.orders.get_order(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order(id, fields=fields, request_options=request_options)
        return _response.data
