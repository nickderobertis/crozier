

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from .raw_client import AsyncRawCustomersClient, RawCustomersClient
from .types.create_customer_response import CreateCustomerResponse
from .types.delete_customer_response import DeleteCustomerResponse
from .types.get_customer_response import GetCustomerResponse
from .types.get_customers_response_item import GetCustomersResponseItem
from .types.update_customer_response import UpdateCustomerResponse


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

    def get_customers(
        self,
        *,
        email: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        include_expanded_fields: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetCustomersResponseItem]:
        """
        Retrieve a list of customers for the authenticated workspace.

        Parameters
        ----------
        email : typing.Optional[str]
            A case-sensitive filter on the list based on the customer's `email` field. The value must be a string.

        external_id : typing.Optional[str]
            A case-sensitive filter on the list based on the customer's `externalId` field. The value must be a string.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetCustomersResponseItem]
            The list of customers.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.customers.get_customers()
        """
        _response = self._raw_client.get_customers(
            email=email,
            external_id=external_id,
            include_expanded_fields=include_expanded_fields,
            request_options=request_options,
        )
        return _response.data

    def create_customer(
        self,
        *,
        external_id: str,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCustomerResponse:
        """
        Create a customer for the authenticated workspace.

        Parameters
        ----------
        external_id : str
            Unique identifier for the customer in the client's app.

        email : typing.Optional[str]
            Email of the customer in the client's app.

        name : typing.Optional[str]
            Name of the customer in the client's app. If not provided, a random name will be generated.

        avatar : typing.Optional[str]
            Avatar URL of the customer in the client's app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCustomerResponse
            The customer was created.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.customers.create_customer(
            external_id="externalId",
        )
        """
        _response = self._raw_client.create_customer(
            external_id=external_id, email=email, name=name, avatar=avatar, request_options=request_options
        )
        return _response.data

    def get_customer(
        self,
        id: str,
        *,
        include_expanded_fields: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        Retrieve a customer by ID for the authenticated workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            The customer object.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.customers.get_customer(
            id="id",
        )
        """
        _response = self._raw_client.get_customer(
            id, include_expanded_fields=include_expanded_fields, request_options=request_options
        )
        return _response.data

    def delete_customer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCustomerResponse:
        """
        Delete a customer from a workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCustomerResponse
            The customer was deleted.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.customers.delete_customer(
            id="id",
        )
        """
        _response = self._raw_client.delete_customer(id, request_options=request_options)
        return _response.data

    def update_customer(
        self,
        id: str,
        *,
        include_expanded_fields: typing.Optional[bool] = None,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateCustomerResponse:
        """
        Update a customer for the authenticated workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        email : typing.Optional[str]
            Email of the customer in the client's app.

        name : typing.Optional[str]
            Name of the customer in the client's app. If not provided, a random name will be generated.

        avatar : typing.Optional[str]
            Avatar URL of the customer in the client's app.

        external_id : typing.Optional[str]
            Unique identifier for the customer in the client's app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCustomerResponse
            The customer was updated.

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.customers.update_customer(
            id="id",
        )
        """
        _response = self._raw_client.update_customer(
            id,
            include_expanded_fields=include_expanded_fields,
            email=email,
            name=name,
            avatar=avatar,
            external_id=external_id,
            request_options=request_options,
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

    async def get_customers(
        self,
        *,
        email: typing.Optional[str] = None,
        external_id: typing.Optional[str] = None,
        include_expanded_fields: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[GetCustomersResponseItem]:
        """
        Retrieve a list of customers for the authenticated workspace.

        Parameters
        ----------
        email : typing.Optional[str]
            A case-sensitive filter on the list based on the customer's `email` field. The value must be a string.

        external_id : typing.Optional[str]
            A case-sensitive filter on the list based on the customer's `externalId` field. The value must be a string.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[GetCustomersResponseItem]
            The list of customers.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.get_customers()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_customers(
            email=email,
            external_id=external_id,
            include_expanded_fields=include_expanded_fields,
            request_options=request_options,
        )
        return _response.data

    async def create_customer(
        self,
        *,
        external_id: str,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCustomerResponse:
        """
        Create a customer for the authenticated workspace.

        Parameters
        ----------
        external_id : str
            Unique identifier for the customer in the client's app.

        email : typing.Optional[str]
            Email of the customer in the client's app.

        name : typing.Optional[str]
            Name of the customer in the client's app. If not provided, a random name will be generated.

        avatar : typing.Optional[str]
            Avatar URL of the customer in the client's app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCustomerResponse
            The customer was created.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.create_customer(
                external_id="externalId",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_customer(
            external_id=external_id, email=email, name=name, avatar=avatar, request_options=request_options
        )
        return _response.data

    async def get_customer(
        self,
        id: str,
        *,
        include_expanded_fields: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCustomerResponse:
        """
        Retrieve a customer by ID for the authenticated workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetCustomerResponse
            The customer object.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.get_customer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_customer(
            id, include_expanded_fields=include_expanded_fields, request_options=request_options
        )
        return _response.data

    async def delete_customer(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> DeleteCustomerResponse:
        """
        Delete a customer from a workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        DeleteCustomerResponse
            The customer was deleted.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.delete_customer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_customer(id, request_options=request_options)
        return _response.data

    async def update_customer(
        self,
        id: str,
        *,
        include_expanded_fields: typing.Optional[bool] = None,
        email: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        avatar: typing.Optional[str] = OMIT,
        external_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> UpdateCustomerResponse:
        """
        Update a customer for the authenticated workspace.

        Parameters
        ----------
        id : str
            The unique identifier of the customer in Dub.

        include_expanded_fields : typing.Optional[bool]
            Whether to include expanded fields on the customer (`link`, `partner`, `discount`).

        email : typing.Optional[str]
            Email of the customer in the client's app.

        name : typing.Optional[str]
            Name of the customer in the client's app. If not provided, a random name will be generated.

        avatar : typing.Optional[str]
            Avatar URL of the customer in the client's app.

        external_id : typing.Optional[str]
            Unique identifier for the customer in the client's app.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        UpdateCustomerResponse
            The customer was updated.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.customers.update_customer(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_customer(
            id,
            include_expanded_fields=include_expanded_fields,
            email=email,
            name=name,
            avatar=avatar,
            external_id=external_id,
            request_options=request_options,
        )
        return _response.data
