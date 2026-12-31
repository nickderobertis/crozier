

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.customer_detail import CustomerDetail
from ..types.tag_id import TagId
from .raw_client import AsyncRawCustomersClient, RawCustomersClient
from .types.get_customers_find_response import GetCustomersFindResponse
from .types.get_customers_id_tags_response import GetCustomersIdTagsResponse
from .types.get_customers_response import GetCustomersResponse
from .types.post_customers_id_tags_response import PostCustomersIdTagsResponse


OMIT = typing.cast(typing.Any, ...)


class CustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCustomersClient
        """
        return self._raw_client

    def list_of_customers(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomersResponse:
        """
        Generation of a list of company users.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersResponse
            Customers.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.customers.list_of_customers()
        """
        _response = self._raw_client.list_of_customers(
            max=max, offset=offset, cursor=cursor, request_options=request_options
        )
        return _response.data

    def find_customer(
        self,
        *,
        code: typing.Optional[str] = None,
        phone: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        exchange_code: typing.Optional[bool] = None,
        total: typing.Optional[float] = None,
        skip_loyalty_total: typing.Optional[float] = None,
        unredeemable_total: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomersFindResponse:
        """
        Search of the customer either by payment code, phone number or UID. Only one of the parameters needs to be sent: code, phone number or UID.

        Parameters
        ----------
        code : typing.Optional[str]
            Payment code.

        phone : typing.Optional[str]
            Phone number in E164 format in url encoded, for example, +79123456789 need to send as %2b79123456789.

        uid : typing.Optional[str]
            Customer UID in the UDS.

        exchange_code : typing.Optional[bool]
            Exchange existing payment promo code (if present in query) to a new long-term one.

        total : typing.Optional[float]
            Total bill amount (in currency units).

        skip_loyalty_total : typing.Optional[float]
            A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).

        unredeemable_total : typing.Optional[float]
            A part of total that cannot be redeemed with points.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersFindResponse
            Customer.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.customers.find_customer()
        """
        _response = self._raw_client.find_customer(
            code=code,
            phone=phone,
            uid=uid,
            exchange_code=exchange_code,
            total=total,
            skip_loyalty_total=skip_loyalty_total,
            unredeemable_total=unredeemable_total,
            request_options=request_options,
        )
        return _response.data

    def get_customer_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomerDetail:
        """
        Get customer information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerDetail
            Customer.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.customers.get_customer_information(
            id=1000000,
        )
        """
        _response = self._raw_client.get_customer_information(id, request_options=request_options)
        return _response.data

    def customer_tags(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCustomersIdTagsResponse:
        """
        Request list of customer tags by customer ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersIdTagsResponse
            List of customer tags.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.customers.customer_tags(
            id=1000000,
        )
        """
        _response = self._raw_client.customer_tags(id, request_options=request_options)
        return _response.data

    def set_customer_tags(
        self, id: int, *, ids: typing.Sequence[TagId], request_options: typing.Optional[RequestOptions] = None
    ) -> PostCustomersIdTagsResponse:
        """
        Set customer tags with the list of company tags ids.

        Parameters
        ----------
        id : int
            Object ID.

        ids : typing.Sequence[TagId]
            List of company tags ids to be set to customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCustomersIdTagsResponse
            List of customer tags.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            signature="YOUR_SIGNATURE",
            username="YOUR_USERNAME",
            password="YOUR_PASSWORD",
        )
        client.customers.set_customer_tags(
            id=1000000,
            ids=[1],
        )
        """
        _response = self._raw_client.set_customer_tags(id, ids=ids, request_options=request_options)
        return _response.data


class AsyncCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCustomersClient
        """
        return self._raw_client

    async def list_of_customers(
        self,
        *,
        max: typing.Optional[int] = None,
        offset: typing.Optional[int] = None,
        cursor: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomersResponse:
        """
        Generation of a list of company users.

        Parameters
        ----------
        max : typing.Optional[int]
            Limit number of results in response.

        offset : typing.Optional[int]
            Rows count to skip.

        cursor : typing.Optional[str]
            Paginate results by cursor.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersResponse
            Customers.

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
            await client.customers.list_of_customers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_of_customers(
            max=max, offset=offset, cursor=cursor, request_options=request_options
        )
        return _response.data

    async def find_customer(
        self,
        *,
        code: typing.Optional[str] = None,
        phone: typing.Optional[str] = None,
        uid: typing.Optional[str] = None,
        exchange_code: typing.Optional[bool] = None,
        total: typing.Optional[float] = None,
        skip_loyalty_total: typing.Optional[float] = None,
        unredeemable_total: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomersFindResponse:
        """
        Search of the customer either by payment code, phone number or UID. Only one of the parameters needs to be sent: code, phone number or UID.

        Parameters
        ----------
        code : typing.Optional[str]
            Payment code.

        phone : typing.Optional[str]
            Phone number in E164 format in url encoded, for example, +79123456789 need to send as %2b79123456789.

        uid : typing.Optional[str]
            Customer UID in the UDS.

        exchange_code : typing.Optional[bool]
            Exchange existing payment promo code (if present in query) to a new long-term one.

        total : typing.Optional[float]
            Total bill amount (in currency units).

        skip_loyalty_total : typing.Optional[float]
            A part of the bill amount for which cashback is not credited and to which the discount does not apply (in currency units).

        unredeemable_total : typing.Optional[float]
            A part of total that cannot be redeemed with points.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersFindResponse
            Customer.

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
            await client.customers.find_customer()


        asyncio.run(main())
        """
        _response = await self._raw_client.find_customer(
            code=code,
            phone=phone,
            uid=uid,
            exchange_code=exchange_code,
            total=total,
            skip_loyalty_total=skip_loyalty_total,
            unredeemable_total=unredeemable_total,
            request_options=request_options,
        )
        return _response.data

    async def get_customer_information(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomerDetail:
        """
        Get customer information.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerDetail
            Customer.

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
            await client.customers.get_customer_information(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_customer_information(id, request_options=request_options)
        return _response.data

    async def customer_tags(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetCustomersIdTagsResponse:
        """
        Request list of customer tags by customer ID.

        Parameters
        ----------
        id : int
            Object ID.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomersIdTagsResponse
            List of customer tags.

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
            await client.customers.customer_tags(
                id=1000000,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.customer_tags(id, request_options=request_options)
        return _response.data

    async def set_customer_tags(
        self, id: int, *, ids: typing.Sequence[TagId], request_options: typing.Optional[RequestOptions] = None
    ) -> PostCustomersIdTagsResponse:
        """
        Set customer tags with the list of company tags ids.

        Parameters
        ----------
        id : int
            Object ID.

        ids : typing.Sequence[TagId]
            List of company tags ids to be set to customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostCustomersIdTagsResponse
            List of customer tags.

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
            await client.customers.set_customer_tags(
                id=1000000,
                ids=[1],
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_customer_tags(id, ids=ids, request_options=request_options)
        return _response.data
