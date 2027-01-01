

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_supplier_request_fields import GetSupplierRequestFields
from ..types.list_supplier_products_request_fields import ListSupplierProductsRequestFields
from ..types.list_supplier_products_request_filter import ListSupplierProductsRequestFilter
from ..types.list_supplier_reviews_request_fields import ListSupplierReviewsRequestFields
from ..types.list_supplier_reviews_request_filter import ListSupplierReviewsRequestFilter
from ..types.list_supplier_sales_request_fields import ListSupplierSalesRequestFields
from ..types.list_supplier_sales_request_filter import ListSupplierSalesRequestFilter
from ..types.list_suppliers_request_fields import ListSuppliersRequestFields
from ..types.list_suppliers_request_filter import ListSuppliersRequestFilter
from ..types.supplier import Supplier
from ..types.supplier_attributes import SupplierAttributes
from ..types.supplier_relationships import SupplierRelationships
from .raw_client import AsyncRawSuppliersClient, RawSuppliersClient
from .types.create_supplier_response import CreateSupplierResponse
from .types.get_supplier_response import GetSupplierResponse
from .types.list_supplier_products_response import ListSupplierProductsResponse
from .types.list_supplier_reviews_response import ListSupplierReviewsResponse
from .types.list_supplier_sales_response import ListSupplierSalesResponse
from .types.list_suppliers_response import ListSuppliersResponse


OMIT = typing.cast(typing.Any, ...)


class SuppliersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawSuppliersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawSuppliersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawSuppliersClient
        """
        return self._raw_client

    def list_suppliers(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSuppliersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSuppliersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSuppliersResponse:
        """
        List all suppliers

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSuppliersRequestFields]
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

        filter : typing.Optional[ListSuppliersRequestFilter]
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
        ListSuppliersResponse
            Paginated collection of suppliers

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.suppliers.list_suppliers()
        """
        _response = self._raw_client.list_suppliers(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def create_supplier(
        self,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSupplierResponse:
        """
        Create a supplier

        Parameters
        ----------
        type : str
            Resource type

        attributes : SupplierAttributes

        id : typing.Optional[str]
            Resource unique identifier (supplier's User id)

            This id is the same id for the owner user who created the supplier

        relationships : typing.Optional[SupplierRelationships]
            Related resources to this supplier resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSupplierResponse
            Supplier created successfully

            The new supplier resource will be returned

        Examples
        --------
        from fern import FernApi, SupplierAttributes

        client = FernApi()
        client.suppliers.create_supplier(
            type="type",
            attributes=SupplierAttributes(),
        )
        """
        _response = self._raw_client.create_supplier(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSupplierResponse:
        """
        Get details about single supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetSupplierRequestFields]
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
        GetSupplierResponse
            specified supplier resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.suppliers.get_supplier(
            id="id",
        )
        """
        _response = self._raw_client.get_supplier(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_supplier(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a supplier by its id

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
        client.suppliers.delete_supplier(
            id="id",
        )
        """
        _response = self._raw_client.delete_supplier(id, request_options=request_options)
        return _response.data

    def update_supplier(
        self,
        id_: str,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplier:
        """
        Update supplier information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : SupplierAttributes

        id : typing.Optional[str]
            Resource unique identifier (supplier's User id)

            This id is the same id for the owner user who created the supplier

        relationships : typing.Optional[SupplierRelationships]
            Related resources to this supplier resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplier
            Supplier information updated successfully

            Supplier resource will be returned

        Examples
        --------
        from fern import FernApi, SupplierAttributes

        client = FernApi()
        client.suppliers.update_supplier(
            id_="id",
            type="type",
            attributes=SupplierAttributes(),
        )
        """
        _response = self._raw_client.update_supplier(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def list_supplier_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierProductsResponse:
        """
        List all products related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierProductsRequestFields]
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

        filter : typing.Optional[ListSupplierProductsRequestFilter]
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
        ListSupplierProductsResponse
            Paginated List of supplier products

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.suppliers.list_supplier_products(
            id="id",
        )
        """
        _response = self._raw_client.list_supplier_products(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_supplier_sales(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierSalesRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierSalesRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierSalesResponse:
        """
        List all sales related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierSalesRequestFields]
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

        filter : typing.Optional[ListSupplierSalesRequestFilter]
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
        ListSupplierSalesResponse
            Paginated List of supplier sales

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.suppliers.list_supplier_sales(
            id="id",
        )
        """
        _response = self._raw_client.list_supplier_sales(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def list_supplier_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierReviewsResponse:
        """
        List all reviews made to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierReviewsRequestFields]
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

        filter : typing.Optional[ListSupplierReviewsRequestFilter]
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
        ListSupplierReviewsResponse
            Paginated List of supplier reviews

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.suppliers.list_supplier_reviews(
            id="id",
        )
        """
        _response = self._raw_client.list_supplier_reviews(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data


class AsyncSuppliersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawSuppliersClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawSuppliersClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawSuppliersClient
        """
        return self._raw_client

    async def list_suppliers(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSuppliersRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSuppliersRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSuppliersResponse:
        """
        List all suppliers

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSuppliersRequestFields]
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

        filter : typing.Optional[ListSuppliersRequestFilter]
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
        ListSuppliersResponse
            Paginated collection of suppliers

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.list_suppliers()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_suppliers(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def create_supplier(
        self,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateSupplierResponse:
        """
        Create a supplier

        Parameters
        ----------
        type : str
            Resource type

        attributes : SupplierAttributes

        id : typing.Optional[str]
            Resource unique identifier (supplier's User id)

            This id is the same id for the owner user who created the supplier

        relationships : typing.Optional[SupplierRelationships]
            Related resources to this supplier resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateSupplierResponse
            Supplier created successfully

            The new supplier resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SupplierAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.create_supplier(
                type="type",
                attributes=SupplierAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_supplier(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetSupplierResponse:
        """
        Get details about single supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetSupplierRequestFields]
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
        GetSupplierResponse
            specified supplier resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.get_supplier(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_supplier(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_supplier(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a supplier by its id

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
            await client.suppliers.delete_supplier(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_supplier(id, request_options=request_options)
        return _response.data

    async def update_supplier(
        self,
        id_: str,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplier:
        """
        Update supplier information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : SupplierAttributes

        id : typing.Optional[str]
            Resource unique identifier (supplier's User id)

            This id is the same id for the owner user who created the supplier

        relationships : typing.Optional[SupplierRelationships]
            Related resources to this supplier resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Supplier
            Supplier information updated successfully

            Supplier resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, SupplierAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.update_supplier(
                id_="id",
                type="type",
                attributes=SupplierAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_supplier(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def list_supplier_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierProductsResponse:
        """
        List all products related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierProductsRequestFields]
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

        filter : typing.Optional[ListSupplierProductsRequestFilter]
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
        ListSupplierProductsResponse
            Paginated List of supplier products

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.list_supplier_products(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_supplier_products(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_supplier_sales(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierSalesRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierSalesRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierSalesResponse:
        """
        List all sales related to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierSalesRequestFields]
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

        filter : typing.Optional[ListSupplierSalesRequestFilter]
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
        ListSupplierSalesResponse
            Paginated List of supplier sales

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.list_supplier_sales(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_supplier_sales(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def list_supplier_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListSupplierReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListSupplierReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListSupplierReviewsResponse:
        """
        List all reviews made to this supplier

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListSupplierReviewsRequestFields]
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

        filter : typing.Optional[ListSupplierReviewsRequestFilter]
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
        ListSupplierReviewsResponse
            Paginated List of supplier reviews

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.suppliers.list_supplier_reviews(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_supplier_reviews(
            id,
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data
