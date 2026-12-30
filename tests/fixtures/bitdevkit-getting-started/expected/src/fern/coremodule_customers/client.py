

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.composite_specification import CompositeSpecification
from ..types.customer_address_model import CustomerAddressModel
from ..types.customer_model import CustomerModel
from ..types.filter_criteria import FilterCriteria
from ..types.filter_model import FilterModel
from ..types.filter_order_criteria import FilterOrderCriteria
from ..types.specification_node import SpecificationNode
from .raw_client import AsyncRawCoremoduleCustomersClient, RawCoremoduleCustomersClient


OMIT = typing.cast(typing.Any, ...)


class CoremoduleCustomersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCoremoduleCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCoremoduleCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCoremoduleCustomersClient
        """
        return self._raw_client

    def getbyid(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CustomerModel:
        """
        Retrieves a single customer by their unique identifier. Returns 404 if the customer is not found.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.getbyid(
            id="id",
        )
        """
        _response = self._raw_client.getbyid(id, request_options=request_options)
        return _response.data

    def update(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomerModel:
        """
        Updates all details of an existing customer. Requires the customer ID in both the route and the request body. The concurrencyVersion must match to prevent conflicting updates (optimistic concurrency). Returns 409 Conflict if the version doesn't match.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.update(
            id_="id",
        )
        """
        _response = self._raw_client.update(
            id_,
            id=id,
            first_name=first_name,
            last_name=last_name,
            number=number,
            date_of_birth=date_of_birth,
            email=email,
            status=status,
            concurrency_version=concurrency_version,
            addresses=addresses,
            request_options=request_options,
        )
        return _response.data

    def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently deletes an existing customer identified by its unique identifier. This operation cannot be undone. Returns 204 No Content on success.

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.delete(
            id="id",
        )
        """
        _response = self._raw_client.delete(id, request_options=request_options)
        return _response.data

    def getall(
        self, *, filter: typing.Optional[FilterModel] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomerModel]:
        """
        Retrieves all customers matching the specified filter criteria. Supports pagination (page, pageSize), sorting (orderings), and filtering.

        Parameters
        ----------
        filter : typing.Optional[FilterModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomerModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.getall()
        """
        _response = self._raw_client.getall(filter=filter, request_options=request_options)
        return _response.data

    def create(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomerModel:
        """
        Creates a new customer with the provided details. The customer number is automatically generated. Returns the created customer with a Location header pointing to the new resource.

        Parameters
        ----------
        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            Created

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.create()
        """
        _response = self._raw_client.create(
            id=id,
            first_name=first_name,
            last_name=last_name,
            number=number,
            date_of_birth=date_of_birth,
            email=email,
            status=status,
            concurrency_version=concurrency_version,
            addresses=addresses,
            request_options=request_options,
        )
        return _response.data

    def search(
        self,
        *,
        page: typing.Optional[int] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        no_tracking: typing.Optional[bool] = OMIT,
        orderings: typing.Optional[typing.Sequence[FilterOrderCriteria]] = OMIT,
        filters: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        includes: typing.Optional[typing.Sequence[str]] = OMIT,
        hierarchy: typing.Optional[str] = OMIT,
        hierarchy_max_depth: typing.Optional[int] = OMIT,
        filter_criteria_schema: typing.Optional[FilterCriteria] = OMIT,
        composite_specification_schema: typing.Optional[CompositeSpecification] = OMIT,
        specification_node_schema: typing.Optional[SpecificationNode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomerModel]:
        """
        Searches for customers matching the specified filter criteria provided in the request body. Use this endpoint for complex filter combinations that don't fit in query strings. Supports pagination, sorting, and filtering.

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        no_tracking : typing.Optional[bool]

        orderings : typing.Optional[typing.Sequence[FilterOrderCriteria]]

        filters : typing.Optional[typing.Sequence[typing.Any]]

        includes : typing.Optional[typing.Sequence[str]]

        hierarchy : typing.Optional[str]

        hierarchy_max_depth : typing.Optional[int]

        filter_criteria_schema : typing.Optional[FilterCriteria]

        composite_specification_schema : typing.Optional[CompositeSpecification]

        specification_node_schema : typing.Optional[SpecificationNode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomerModel]
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.search()
        """
        _response = self._raw_client.search(
            page=page,
            page_size=page_size,
            no_tracking=no_tracking,
            orderings=orderings,
            filters=filters,
            includes=includes,
            hierarchy=hierarchy,
            hierarchy_max_depth=hierarchy_max_depth,
            filter_criteria_schema=filter_criteria_schema,
            composite_specification_schema=composite_specification_schema,
            specification_node_schema=specification_node_schema,
            request_options=request_options,
        )
        return _response.data

    def updatestatus(
        self, id: str, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomerModel:
        """
        Updates only the status of an existing customer (e.g., Lead, Active, Retired). This is a partial update operation that modifies only the status field. Valid status values: "Lead", "Active", "Retired".

        Parameters
        ----------
        id : str

        status : typing.Optional[str]
            Gets or sets the new status value for the customer.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )
        client.coremodule_customers.updatestatus(
            id="id",
        )
        """
        _response = self._raw_client.updatestatus(id, status=status, request_options=request_options)
        return _response.data


class AsyncCoremoduleCustomersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCoremoduleCustomersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCoremoduleCustomersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCoremoduleCustomersClient
        """
        return self._raw_client

    async def getbyid(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> CustomerModel:
        """
        Retrieves a single customer by their unique identifier. Returns 404 if the customer is not found.

        Parameters
        ----------
        id : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.getbyid(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.getbyid(id, request_options=request_options)
        return _response.data

    async def update(
        self,
        id_: str,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomerModel:
        """
        Updates all details of an existing customer. Requires the customer ID in both the route and the request body. The concurrencyVersion must match to prevent conflicting updates (optimistic concurrency). Returns 409 Conflict if the version doesn't match.

        Parameters
        ----------
        id_ : str

        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.update(
                id_="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update(
            id_,
            id=id,
            first_name=first_name,
            last_name=last_name,
            number=number,
            date_of_birth=date_of_birth,
            email=email,
            status=status,
            concurrency_version=concurrency_version,
            addresses=addresses,
            request_options=request_options,
        )
        return _response.data

    async def delete(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Permanently deletes an existing customer identified by its unique identifier. This operation cannot be undone. Returns 204 No Content on success.

        Parameters
        ----------
        id : str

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
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.delete(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete(id, request_options=request_options)
        return _response.data

    async def getall(
        self, *, filter: typing.Optional[FilterModel] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomerModel]:
        """
        Retrieves all customers matching the specified filter criteria. Supports pagination (page, pageSize), sorting (orderings), and filtering.

        Parameters
        ----------
        filter : typing.Optional[FilterModel]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomerModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.getall()


        asyncio.run(main())
        """
        _response = await self._raw_client.getall(filter=filter, request_options=request_options)
        return _response.data

    async def create(
        self,
        *,
        id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        number: typing.Optional[str] = OMIT,
        date_of_birth: typing.Optional[dt.date] = OMIT,
        email: typing.Optional[str] = OMIT,
        status: typing.Optional[str] = OMIT,
        concurrency_version: typing.Optional[str] = OMIT,
        addresses: typing.Optional[typing.Sequence[CustomerAddressModel]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CustomerModel:
        """
        Creates a new customer with the provided details. The customer number is automatically generated. Returns the created customer with a Location header pointing to the new resource.

        Parameters
        ----------
        id : typing.Optional[str]
            Gets or sets the unique identifier of the customer.

        first_name : typing.Optional[str]
            Gets or sets the customer's first name.

        last_name : typing.Optional[str]
            Gets or sets the customer's last name.

        number : typing.Optional[str]
            Gets or sets the customer number in format CUS-YYYY-NNNNNN (e.g., CUS-2024-100000).
            This is a system-generated sequential identifier unique per year.

        date_of_birth : typing.Optional[dt.date]
            Gets or sets the date of birth of the customer (optional).

        email : typing.Optional[str]
            Gets or sets the customer's email address.

        status : typing.Optional[str]
            Gets or sets the current status of the customer as a string value.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for valid values.

        concurrency_version : typing.Optional[str]
            Gets or sets the concurrency version token (as a string Guid).
            Used for optimistic concurrency control to prevent conflicting updates.
            Must be provided when updating to ensure the entity hasn't been modified by another operation.

        addresses : typing.Optional[typing.Sequence[CustomerAddressModel]]
            Gets or sets the collection of addresses associated with this customer.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            Created

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.create()


        asyncio.run(main())
        """
        _response = await self._raw_client.create(
            id=id,
            first_name=first_name,
            last_name=last_name,
            number=number,
            date_of_birth=date_of_birth,
            email=email,
            status=status,
            concurrency_version=concurrency_version,
            addresses=addresses,
            request_options=request_options,
        )
        return _response.data

    async def search(
        self,
        *,
        page: typing.Optional[int] = OMIT,
        page_size: typing.Optional[int] = OMIT,
        no_tracking: typing.Optional[bool] = OMIT,
        orderings: typing.Optional[typing.Sequence[FilterOrderCriteria]] = OMIT,
        filters: typing.Optional[typing.Sequence[typing.Any]] = OMIT,
        includes: typing.Optional[typing.Sequence[str]] = OMIT,
        hierarchy: typing.Optional[str] = OMIT,
        hierarchy_max_depth: typing.Optional[int] = OMIT,
        filter_criteria_schema: typing.Optional[FilterCriteria] = OMIT,
        composite_specification_schema: typing.Optional[CompositeSpecification] = OMIT,
        specification_node_schema: typing.Optional[SpecificationNode] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> typing.List[CustomerModel]:
        """
        Searches for customers matching the specified filter criteria provided in the request body. Use this endpoint for complex filter combinations that don't fit in query strings. Supports pagination, sorting, and filtering.

        Parameters
        ----------
        page : typing.Optional[int]

        page_size : typing.Optional[int]

        no_tracking : typing.Optional[bool]

        orderings : typing.Optional[typing.Sequence[FilterOrderCriteria]]

        filters : typing.Optional[typing.Sequence[typing.Any]]

        includes : typing.Optional[typing.Sequence[str]]

        hierarchy : typing.Optional[str]

        hierarchy_max_depth : typing.Optional[int]

        filter_criteria_schema : typing.Optional[FilterCriteria]

        composite_specification_schema : typing.Optional[CompositeSpecification]

        specification_node_schema : typing.Optional[SpecificationNode]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomerModel]
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.search()


        asyncio.run(main())
        """
        _response = await self._raw_client.search(
            page=page,
            page_size=page_size,
            no_tracking=no_tracking,
            orderings=orderings,
            filters=filters,
            includes=includes,
            hierarchy=hierarchy,
            hierarchy_max_depth=hierarchy_max_depth,
            filter_criteria_schema=filter_criteria_schema,
            composite_specification_schema=composite_specification_schema,
            specification_node_schema=specification_node_schema,
            request_options=request_options,
        )
        return _response.data

    async def updatestatus(
        self, id: str, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> CustomerModel:
        """
        Updates only the status of an existing customer (e.g., Lead, Active, Retired). This is a partial update operation that modifies only the status field. Valid status values: "Lead", "Active", "Retired".

        Parameters
        ----------
        id : str

        status : typing.Optional[str]
            Gets or sets the new status value for the customer.
            Valid values: "Lead", "Active", "Retired". See CustomerStatus enumeration for details.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CustomerModel
            OK

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
            base_url="https://yourhost.com/path/to/api",
        )


        async def main() -> None:
            await client.coremodule_customers.updatestatus(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.updatestatus(id, status=status, request_options=request_options)
        return _response.data
