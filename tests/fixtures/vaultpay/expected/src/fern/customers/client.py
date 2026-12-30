

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.address import Address
from ..types.customer import Customer
from .raw_client import AsyncRawCustomersClient, RawCustomersClient
from .types.delete_customer_response import DeleteCustomerResponse
from .types.list_customers_response import ListCustomersResponse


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

    def list_customers(
        self,
        *,
        limit: typing.Optional[int] = None,
        email: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCustomersResponse:
        """
        Returns a paginated list of customers.

        Parameters
        ----------
        limit : typing.Optional[int]

        email : typing.Optional[str]
            Filter by exact email match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCustomersResponse
            List of customers

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.customers.list_customers()
        """
        _response = self._raw_client.list_customers(limit=limit, email=email, request_options=request_options)
        return _response.data

    def create_customer(
        self,
        *,
        email: str,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Customer:
        """
        Creates a new customer profile. Customer profiles allow you to store payment methods and track charge history.

        Parameters
        ----------
        email : str

        name : typing.Optional[str]

        phone : typing.Optional[str]
            Phone number in E.164 format

        address : typing.Optional[Address]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.customers.create_customer(
            email="email",
        )
        """
        _response = self._raw_client.create_customer(
            email=email, name=name, phone=phone, address=address, metadata=metadata, request_options=request_options
        )
        return _response.data

    def get_customer(self, customer_id: str, *, request_options: typing.Optional[RequestOptions] = None) -> Customer:
        """
        Parameters
        ----------
        customer_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer details

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.customers.get_customer(
            customer_id="customer_id",
        )
        """
        _response = self._raw_client.get_customer(customer_id, request_options=request_options)
        return _response.data

    def delete_customer(
        self, customer_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCustomerResponse:
        """
        **Deprecated.** Use `POST /customers/{customer_id}/archive` instead.

        Permanently deletes a customer and all associated payment methods.
        This action cannot be undone. Any active subscriptions are immediately canceled.

        Parameters
        ----------
        customer_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCustomerResponse
            Customer deleted

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.customers.delete_customer(
            customer_id="customer_id",
        )
        """
        _response = self._raw_client.delete_customer(customer_id, request_options=request_options)
        return _response.data

    def update_customer(
        self,
        customer_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Customer:
        """
        Updates the specified customer by setting the values of the parameters passed. Any parameters not provided are left unchanged.

        Parameters
        ----------
        customer_id : str

        name : typing.Optional[str]

        email : typing.Optional[str]

        phone : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer updated

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )
        client.customers.update_customer(
            customer_id="customer_id",
        )
        """
        _response = self._raw_client.update_customer(
            customer_id, name=name, email=email, phone=phone, metadata=metadata, request_options=request_options
        )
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

    async def list_customers(
        self,
        *,
        limit: typing.Optional[int] = None,
        email: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCustomersResponse:
        """
        Returns a paginated list of customers.

        Parameters
        ----------
        limit : typing.Optional[int]

        email : typing.Optional[str]
            Filter by exact email match

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListCustomersResponse
            List of customers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.list_customers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_customers(limit=limit, email=email, request_options=request_options)
        return _response.data

    async def create_customer(
        self,
        *,
        email: str,
        name: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        address: typing.Optional[Address] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Customer:
        """
        Creates a new customer profile. Customer profiles allow you to store payment methods and track charge history.

        Parameters
        ----------
        email : str

        name : typing.Optional[str]

        phone : typing.Optional[str]
            Phone number in E.164 format

        address : typing.Optional[Address]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.create_customer(
                email="email",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_customer(
            email=email, name=name, phone=phone, address=address, metadata=metadata, request_options=request_options
        )
        return _response.data

    async def get_customer(
        self, customer_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> Customer:
        """
        Parameters
        ----------
        customer_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer details

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.get_customer(
                customer_id="customer_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_customer(customer_id, request_options=request_options)
        return _response.data

    async def delete_customer(
        self, customer_id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCustomerResponse:
        """
        **Deprecated.** Use `POST /customers/{customer_id}/archive` instead.

        Permanently deletes a customer and all associated payment methods.
        This action cannot be undone. Any active subscriptions are immediately canceled.

        Parameters
        ----------
        customer_id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCustomerResponse
            Customer deleted

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.delete_customer(
                customer_id="customer_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_customer(customer_id, request_options=request_options)
        return _response.data

    async def update_customer(
        self,
        customer_id: str,
        *,
        name: typing.Optional[str] = OMIT,
        email: typing.Optional[str] = OMIT,
        phone: typing.Optional[str] = OMIT,
        metadata: typing.Optional[typing.Dict[str, str]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Customer:
        """
        Updates the specified customer by setting the values of the parameters passed. Any parameters not provided are left unchanged.

        Parameters
        ----------
        customer_id : str

        name : typing.Optional[str]

        email : typing.Optional[str]

        phone : typing.Optional[str]

        metadata : typing.Optional[typing.Dict[str, str]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Customer
            Customer updated

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            api_key="YOUR_API_KEY",
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.update_customer(
                customer_id="customer_id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_customer(
            customer_id, name=name, email=email, phone=phone, metadata=metadata, request_options=request_options
        )
        return _response.data
