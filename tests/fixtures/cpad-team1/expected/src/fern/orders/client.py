

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_order_request_fields import GetOrderRequestFields
from ..types.get_payment_order_request_fields import GetPaymentOrderRequestFields
from ..types.list_orders_request_fields import ListOrdersRequestFields
from ..types.list_orders_request_filter import ListOrdersRequestFilter
from ..types.order import Order
from .raw_client import AsyncRawOrdersClient, RawOrdersClient
from .types.get_order_response import GetOrderResponse
from .types.get_payment_order_response import GetPaymentOrderResponse
from .types.list_orders_response import ListOrdersResponse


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

    def list_orders(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListOrdersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListOrdersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrdersResponse:
        """
        List collection of orders

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListOrdersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListOrdersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOrdersResponse
            Paginated list of orders

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.list_orders()
        """
        _response = self._raw_client.list_orders(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def create_order(
        self, *, data: typing.Optional[Order] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Order:
        """
        Create an Order

        Parameters
        ----------
        data : typing.Optional[Order]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Order
            Order created successfully.

            Order resource will be returned

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.create_order()
        """
        _response = self._raw_client.create_order(data=data, request_options=request_options)
        return _response.data

    def get_order(
        self,
        id: str,
        *,
        fields: typing.Optional[GetOrderRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOrderResponse:
        """
        Get details about single order

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetOrderRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrderResponse
            Specified order resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.get_order(
            id="id",
        )
        """
        _response = self._raw_client.get_order(id, fields=fields, request_options=request_options)
        return _response.data

    def checkout_order(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Create a stripe payment intent for an order that will be used client side for checkout

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.checkout_order(
            id="id",
        )
        """
        _response = self._raw_client.checkout_order(id, request_options=request_options)
        return _response.data

    def cancel_order(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Cancel the order and refund the payment of the order if paid

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.cancel_order(
            id="id",
        )
        """
        _response = self._raw_client.cancel_order(id, request_options=request_options)
        return _response.data

    def get_payment_order(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPaymentOrderRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPaymentOrderResponse:
        """
        Get the order related to this payment

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPaymentOrderRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPaymentOrderResponse
            Order resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.orders.get_payment_order(
            id="id",
        )
        """
        _response = self._raw_client.get_payment_order(id, fields=fields, request_options=request_options)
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

    async def list_orders(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListOrdersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListOrdersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrdersResponse:
        """
        List collection of orders

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListOrdersRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        include : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Include resources that is in relationship to this resource

            Specified resources types must be in **lowercase**

            If an empty value provided, this parameter will be **ignored**

            If an unknown relationship provided, `ValidationError` will be returned

            Included resources will be embeded in a field called **included** in the body of every parent resource

            **NOTE:** you can't include resources that is in relationship with the included resources
            (only one level of inclusion is allowed)
            .i.e you can include the *Products* resources that is in relationship with the *User*
            but you can't include the *Reviews* resources that is related to the *Products* resources.

            Example:

        sort : typing.Optional[typing.Union[str, typing.Sequence[str]]]
            Sort results by one or multiable fields seprated by comma (,).

            If the field name is prefixed by a minus (-) then sort order will be descending

            Specified resources types must be in **lowercase**.

            Fields names must be in **snake case**

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            The sort order for each sort field will be in ascending order by default

        filter : typing.Optional[ListOrdersRequestFilter]
            Filter results by specific fields values

            Fields names must be in **snake case**

            Specified resources types must be in **lowercase**.

            If an empty value provided, the parameter will be **ignored**

            If an unknown field name or resource type provided, `ValidationError` will be returned

            If an ambiguous or wrong syntax provided, `ValidationError` will be returned

            Syntax and usage:
            -------
            *field_name* **operation** "value"

            Supported operations:
            --------
            | Operation | Description                                                             | Applied for               |
            |-----------|-------------------------------------------------------------------------|---------------------------|
            | >         | Field value is greater than "value"                                     | integer - Date            |
            | >=        | Field value is greater than or equal "value"                            | integer - Date            |
            | <         | Field value is less than "value"                                        | integer - Date            |
            | <=        | Field value is less than or equal "value"                               | integer - Date            |
            | =         | Field value is equal to "value"<br>NOTE: "value" is **case sensitive**  | integer - string - Date   |
            | like      | Field value is like "value"                                             | string                    |
            | and       | Logical AND                                                             | NA                        |
            | or        | Logical OR                                                              | NA                        |
            | ()        | Group logical operators together                                        | NA                        |

        limit : typing.Optional[float]
            Specify the limit of a paginated resources per page

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOrdersResponse
            Paginated list of orders

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.list_orders()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_orders(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def create_order(
        self, *, data: typing.Optional[Order] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> Order:
        """
        Create an Order

        Parameters
        ----------
        data : typing.Optional[Order]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Order
            Order created successfully.

            Order resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.create_order()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_order(data=data, request_options=request_options)
        return _response.data

    async def get_order(
        self,
        id: str,
        *,
        fields: typing.Optional[GetOrderRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetOrderResponse:
        """
        Get details about single order

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetOrderRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetOrderResponse
            Specified order resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.get_order(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_order(id, fields=fields, request_options=request_options)
        return _response.data

    async def checkout_order(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Create a stripe payment intent for an order that will be used client side for checkout

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.checkout_order(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.checkout_order(id, request_options=request_options)
        return _response.data

    async def cancel_order(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Cancel the order and refund the payment of the order if paid

        Parameters
        ----------
        id : str
            Resource unique identifier

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.cancel_order(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.cancel_order(id, request_options=request_options)
        return _response.data

    async def get_payment_order(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPaymentOrderRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetPaymentOrderResponse:
        """
        Get the order related to this payment

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPaymentOrderRequestFields]
            Fields to be returned in the response indexed by resource type

            Resource type must be singular

            Names of the fields must be in **snake case**

            If no fields specified, an **empty** *attributes* field will be returned

            If an unknown field name or resource type provided, `ValidationError` will be returned

            **NOTE:** It can be used in conjunction with the *inlcude* parameter
            to specify the fields of the inlcuded resources.

            Example: ?include=reviews&fields[users]=email&fields[reviews]=rate

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPaymentOrderResponse
            Order resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.orders.get_payment_order(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payment_order(id, fields=fields, request_options=request_options)
        return _response.data
