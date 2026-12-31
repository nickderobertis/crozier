

import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.category import Category
from ..types.category_attributes import CategoryAttributes
from ..types.category_relationships import CategoryRelationships
from ..types.get_cetegory_parent_request_fields import GetCetegoryParentRequestFields
from ..types.get_cetegory_request_fields import GetCetegoryRequestFields
from ..types.list_categories_request_fields import ListCategoriesRequestFields
from ..types.list_categories_request_filter import ListCategoriesRequestFilter
from ..types.list_category_products_request_fields import ListCategoryProductsRequestFields
from ..types.list_category_products_request_filter import ListCategoryProductsRequestFilter
from .raw_client import AsyncRawCategoriesClient, RawCategoriesClient
from .types.create_category_response import CreateCategoryResponse
from .types.get_cetegory_parent_response import GetCetegoryParentResponse
from .types.get_cetegory_response import GetCetegoryResponse
from .types.list_categories_response import ListCategoriesResponse
from .types.list_category_products_response import ListCategoryProductsResponse


OMIT = typing.cast(typing.Any, ...)


class CategoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawCategoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawCategoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawCategoriesClient
        """
        return self._raw_client

    def list_categories(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListCategoriesRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListCategoriesRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCategoriesResponse:
        """
        List all categories resources

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListCategoriesRequestFields]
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

        filter : typing.Optional[ListCategoriesRequestFilter]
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
        ListCategoriesResponse
            Paginated list of categories

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.categories.list_categories()
        """
        _response = self._raw_client.list_categories(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    def create_category(
        self,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCategoryResponse:
        """
        Create a new Category

        Parameters
        ----------
        type : str
            Resource type

        attributes : CategoryAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[CategoryRelationships]
            Related resources to this category resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCategoryResponse
            Product created successfully.

            The new category resource will be returned

        Examples
        --------
        from fern import CategoryAttributes, FernApi

        client = FernApi()
        client.categories.create_category(
            type="type",
            attributes=CategoryAttributes(
                name="name",
            ),
        )
        """
        _response = self._raw_client.create_category(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCetegoryResponse:
        """
        Get details about single category.

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetCetegoryRequestFields]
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
        GetCetegoryResponse
            Specified category resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.categories.get_cetegory(
            id="id",
        )
        """
        _response = self._raw_client.get_cetegory(id, fields=fields, request_options=request_options)
        return _response.data

    def delete_cetegory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a cetegory by its id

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
        client.categories.delete_cetegory(
            id="id",
        )
        """
        _response = self._raw_client.delete_cetegory(id, request_options=request_options)
        return _response.data

    def update_cetegory(
        self,
        id_: str,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Category:
        """
        Update product information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : CategoryAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[CategoryRelationships]
            Related resources to this category resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Category
            Cetegory information updated successfully.

        Examples
        --------
        from fern import CategoryAttributes, FernApi

        client = FernApi()
        client.categories.update_cetegory(
            id_="id",
            type="type",
            attributes=CategoryAttributes(
                name="name",
            ),
        )
        """
        _response = self._raw_client.update_cetegory(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    def get_cetegory_parent(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryParentRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCetegoryParentResponse:
        """
        Get the parent category of a category

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetCetegoryParentRequestFields]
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
        GetCetegoryParentResponse
            Specified category resource

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.categories.get_cetegory_parent(
            id="id",
        )
        """
        _response = self._raw_client.get_cetegory_parent(id, fields=fields, request_options=request_options)
        return _response.data

    def list_category_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListCategoryProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListCategoryProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCategoryProductsResponse:
        """
        List all products related to this category

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListCategoryProductsRequestFields]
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

        filter : typing.Optional[ListCategoryProductsRequestFilter]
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
        ListCategoryProductsResponse
            Paginated List of products

        Examples
        --------
        from fern import FernApi

        client = FernApi()
        client.categories.list_category_products(
            id="id",
        )
        """
        _response = self._raw_client.list_category_products(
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


class AsyncCategoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawCategoriesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawCategoriesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawCategoriesClient
        """
        return self._raw_client

    async def list_categories(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListCategoriesRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListCategoriesRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCategoriesResponse:
        """
        List all categories resources

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListCategoriesRequestFields]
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

        filter : typing.Optional[ListCategoriesRequestFilter]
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
        ListCategoriesResponse
            Paginated list of categories

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.list_categories()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_categories(
            page=page,
            fields=fields,
            include=include,
            sort=sort,
            filter=filter,
            limit=limit,
            request_options=request_options,
        )
        return _response.data

    async def create_category(
        self,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> CreateCategoryResponse:
        """
        Create a new Category

        Parameters
        ----------
        type : str
            Resource type

        attributes : CategoryAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[CategoryRelationships]
            Related resources to this category resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        CreateCategoryResponse
            Product created successfully.

            The new category resource will be returned

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CategoryAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.create_category(
                type="type",
                attributes=CategoryAttributes(
                    name="name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_category(
            type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCetegoryResponse:
        """
        Get details about single category.

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetCetegoryRequestFields]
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
        GetCetegoryResponse
            Specified category resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.get_cetegory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cetegory(id, fields=fields, request_options=request_options)
        return _response.data

    async def delete_cetegory(self, id: str, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete a cetegory by its id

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
            await client.categories.delete_cetegory(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_cetegory(id, request_options=request_options)
        return _response.data

    async def update_cetegory(
        self,
        id_: str,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> Category:
        """
        Update product information

        Parameters
        ----------
        id_ : str
            Resource unique identifier

        type : str
            Resource type

        attributes : CategoryAttributes

        id : typing.Optional[str]
            Resource unique identifier

        relationships : typing.Optional[CategoryRelationships]
            Related resources to this category resource

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Category
            Cetegory information updated successfully.

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi, CategoryAttributes

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.update_cetegory(
                id_="id",
                type="type",
                attributes=CategoryAttributes(
                    name="name",
                ),
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_cetegory(
            id_, type=type, attributes=attributes, id=id, relationships=relationships, request_options=request_options
        )
        return _response.data

    async def get_cetegory_parent(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryParentRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> GetCetegoryParentResponse:
        """
        Get the parent category of a category

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetCetegoryParentRequestFields]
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
        GetCetegoryParentResponse
            Specified category resource

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.get_cetegory_parent(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_cetegory_parent(id, fields=fields, request_options=request_options)
        return _response.data

    async def list_category_products(
        self,
        id: str,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListCategoryProductsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListCategoryProductsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> ListCategoryProductsResponse:
        """
        List all products related to this category

        Parameters
        ----------
        id : str
            Resource unique identifier

        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListCategoryProductsRequestFields]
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

        filter : typing.Optional[ListCategoryProductsRequestFilter]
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
        ListCategoryProductsResponse
            Paginated List of products

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi()


        async def main() -> None:
            await client.categories.list_category_products(
                id="id",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_category_products(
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
