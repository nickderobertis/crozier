

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.get_product_cetegory_request_fields import GetProductCetegoryRequestFields
from ..types.get_product_request_fields import GetProductRequestFields
from ..types.get_product_supplier_request_fields import GetProductSupplierRequestFields
from ..types.list_order_products_request_fields import ListOrderProductsRequestFields
from ..types.list_order_products_request_filter import ListOrderProductsRequestFilter
from ..types.list_product_reviews_request_fields import ListProductReviewsRequestFields
from ..types.list_product_reviews_request_filter import ListProductReviewsRequestFilter
from ..types.list_products_request_fields import ListProductsRequestFields
from ..types.list_products_request_filter import ListProductsRequestFilter
from ..types.product import Product
from ..types.product_attributes import ProductAttributes
from ..types.product_relationships import ProductRelationships
from ..types.supplier import Supplier
from .raw_client import AsyncRawProductsClient, RawProductsClient
from .types.create_product_response import CreateProductResponse
from .types.get_product_cetegory_response import GetProductCetegoryResponse
from .types.get_product_response import GetProductResponse
from .types.list_order_products_response import ListOrderProductsResponse
from .types.list_product_reviews_response import ListProductReviewsResponse
from .types.list_products_response import ListProductsResponse


OMIT = typing.cast(typing.Any, ...)


class ProductsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawProductsClient
        """
        return self._raw_client

    def list_products(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProductsResponse:
        """
        List all products

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListProductsRequestFields]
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

        filter : typing.Optional[ListProductsRequestFilter]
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
        ListProductsResponse
            Paginated collection of products

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.list_products()
        """
        _response = self._raw_client.list_products(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def create_product(
        self,
        *,
        type: str,
        attributes: ProductAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ProductRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateProductResponse:
        """
        Create a product

        Parameters
        ----------
        type : str
            Resource type

        attributes : ProductAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ProductRelationships]
            Related resources to this product resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProductResponse
            Product created successfully

            The new products resource will be returned

        Examples
        --------
        from fern import FernApi, ProductAttributes

        client = FernApi()
        client.products.create_product(
            type="type",
            attributes=ProductAttributes(),
        )
        """
        _response = self._raw_client.create_product(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_product(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProductResponse:
        """
        Get details about single product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductRequestFields]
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
        GetProductResponse
            Specified products resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.get_product(
            id="id",
        )
        """
        _response = self._raw_client.get_product(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_product(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete product by its id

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
        client.products.delete_product(
            id="id",
        )
        """
        _response = self._raw_client.delete_product(id, request_options=request_options)
        return _response.data

    def update_product(
        self,
        id_: str,
        *,
        type: str,
        attributes: ProductAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ProductRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update product information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : ProductAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ProductRelationships]
            Related resources to this product resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product information updated successfully

        Examples
        --------
        from fern import FernApi, ProductAttributes

        client = FernApi()
        client.products.update_product(
            id_="id",
            type="type",
            attributes=ProductAttributes(),
        )
        """
        _response = self._raw_client.update_product(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def list_product_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListProductReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListProductReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProductReviewsResponse:
        """
        List all reviews related to this product

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListProductReviewsRequestFields]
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

        filter : typing.Optional[ListProductReviewsRequestFilter]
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
        ListProductReviewsResponse
            Paginated List of product reviews

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.list_product_reviews(
            id="id",
        )
        """
        _response = self._raw_client.list_product_reviews(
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

    def get_product_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplier:
        """
        Get the supplier of the product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductSupplierRequestFields]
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
        Supplier
            Supplier resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.get_product_supplier(
            id="id",
        )
        """
        _response = self._raw_client.get_product_supplier(id, fields=fields, request_options=request_options)
        return _response.data

    def get_product_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProductCetegoryResponse:
        """
        Get the category of this prodcut

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductCetegoryRequestFields]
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
        GetProductCetegoryResponse
            Category resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.get_product_cetegory(
            id="id",
        )
        """
        _response = self._raw_client.get_product_cetegory(id, fields=fields, request_options=request_options)
        return _response.data

    def list_order_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListOrderProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListOrderProductsRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrderProductsResponse:
        """
        List collection of products in an order

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListOrderProductsRequestFields]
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

        filter : typing.Optional[ListOrderProductsRequestFilter]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOrderProductsResponse
            Paginated list of products

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.products.list_order_products(
            id="id",
        )
        """
        _response = self._raw_client.list_order_products(
            id, page=page, fields=fields, include=include, sort=sort, filter=filter, request_options=request_options
        )
        return _response.data


class AsyncProductsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawProductsClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawProductsClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawProductsClient
        """
        return self._raw_client

    async def list_products(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProductsResponse:
        """
        List all products

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListProductsRequestFields]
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

        filter : typing.Optional[ListProductsRequestFilter]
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
        ListProductsResponse
            Paginated collection of products

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.list_products()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_products(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def create_product(
        self,
        *,
        type: str,
        attributes: ProductAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ProductRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateProductResponse:
        """
        Create a product

        Parameters
        ----------
        type : str
            Resource type

        attributes : ProductAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ProductRelationships]
            Related resources to this product resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateProductResponse
            Product created successfully

            The new products resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProductAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.create_product(
                type="type",
                attributes=ProductAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_product(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_product(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProductResponse:
        """
        Get details about single product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductRequestFields]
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
        GetProductResponse
            Specified products resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.get_product(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_product(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete product by its id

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
            await client.products.delete_product(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_product(id, request_options=request_options)
        return _response.data

    async def update_product(
        self,
        id_: str,
        *,
        type: str,
        attributes: ProductAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[ProductRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Product:
        """
        Update product information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : ProductAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[ProductRelationships]
            Related resources to this product resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Product
            Product information updated successfully

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, ProductAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.update_product(
                id_="id",
                type="type",
                attributes=ProductAttributes(),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_product(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def list_product_reviews(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListProductReviewsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListProductReviewsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListProductReviewsResponse:
        """
        List all reviews related to this product

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListProductReviewsRequestFields]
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

        filter : typing.Optional[ListProductReviewsRequestFilter]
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
        ListProductReviewsResponse
            Paginated List of product reviews

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.list_product_reviews(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_product_reviews(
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

    async def get_product_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Supplier:
        """
        Get the supplier of the product

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductSupplierRequestFields]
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
        Supplier
            Supplier resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.get_product_supplier(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product_supplier(id, fields=fields, request_options=request_options)
        return _response.data

    async def get_product_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetProductCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetProductCetegoryResponse:
        """
        Get the category of this prodcut

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetProductCetegoryRequestFields]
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
        GetProductCetegoryResponse
            Category resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.get_product_cetegory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_product_cetegory(id, fields=fields, request_options=request_options)
        return _response.data

    async def list_order_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListOrderProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListOrderProductsRequestFilter] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListOrderProductsResponse:
        """
        List collection of products in an order

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListOrderProductsRequestFields]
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

        filter : typing.Optional[ListOrderProductsRequestFilter]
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

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        ListOrderProductsResponse
            Paginated list of products

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.products.list_order_products(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_order_products(
            id, page=page, fields=fields, include=include, sort=sort, filter=filter, request_options=request_options
        )
        return _response.data
