

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..types.category import Category
from ..types.category_attributes import CategoryAttributes
from ..types.category_relationships import CategoryRelationships
from ..types.get_cetegory_parent_request_fields import GetCetegoryParentRequestFields
from ..types.get_cetegory_request_fields import GetCetegoryRequestFields
from ..types.list_categories_request_fields import ListCategoriesRequestFields
from ..types.list_categories_request_filter import ListCategoriesRequestFilter
from ..types.list_category_products_request_fields import ListCategoryProductsRequestFields
from ..types.list_category_products_request_filter import ListCategoryProductsRequestFilter
from .types.create_category_response import CreateCategoryResponse
from .types.get_cetegory_parent_response import GetCetegoryParentResponse
from .types.get_cetegory_response import GetCetegoryResponse
from .types.list_categories_response import ListCategoriesResponse
from .types.list_category_products_response import ListCategoryProductsResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCategoriesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[ListCategoriesResponse]:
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
        HttpResponse[ListCategoriesResponse]
            Paginated list of categories
        """
        _response = self._client_wrapper.httpx_client.request(
            "categories",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListCategoriesRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListCategoriesRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCategoriesResponse,
                    parse_obj_as(
                        type_=ListCategoriesResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_category(
        self,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateCategoryResponse]:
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
        HttpResponse[CreateCategoryResponse]
            Product created successfully.

            The new category resource will be returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "categories",
            method="POST",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=CategoryAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=CategoryRelationships, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateCategoryResponse,
                    parse_obj_as(
                        type_=CreateCategoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCetegoryResponse]:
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
        HttpResponse[GetCetegoryResponse]
            Specified category resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetCetegoryRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCetegoryResponse,
                    parse_obj_as(
                        type_=GetCetegoryResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_cetegory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_cetegory(
        self,
        id_: str,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Category]:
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
        HttpResponse[Category]
            Cetegory information updated successfully.
        """
        _response = self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=CategoryAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=CategoryRelationships, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Category,
                    parse_obj_as(
                        type_=Category,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_cetegory_parent(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryParentRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetCetegoryParentResponse]:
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
        HttpResponse[GetCetegoryParentResponse]
            Specified category resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}/parent",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetCetegoryParentRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCetegoryParentResponse,
                    parse_obj_as(
                        type_=GetCetegoryParentResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> HttpResponse[ListCategoryProductsResponse]:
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
        HttpResponse[ListCategoryProductsResponse]
            Paginated List of products
        """
        _response = self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}/products",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListCategoryProductsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListCategoryProductsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCategoryProductsResponse,
                    parse_obj_as(
                        type_=ListCategoryProductsResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawCategoriesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[ListCategoriesResponse]:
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
        AsyncHttpResponse[ListCategoriesResponse]
            Paginated list of categories
        """
        _response = await self._client_wrapper.httpx_client.request(
            "categories",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListCategoriesRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListCategoriesRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCategoriesResponse,
                    parse_obj_as(
                        type_=ListCategoriesResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_category(
        self,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateCategoryResponse]:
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
        AsyncHttpResponse[CreateCategoryResponse]
            Product created successfully.

            The new category resource will be returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "categories",
            method="POST",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=CategoryAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=CategoryRelationships, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateCategoryResponse,
                    parse_obj_as(
                        type_=CreateCategoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cetegory(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCetegoryResponse]:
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
        AsyncHttpResponse[GetCetegoryResponse]
            Specified category resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetCetegoryRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCetegoryResponse,
                    parse_obj_as(
                        type_=GetCetegoryResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_cetegory(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_cetegory(
        self,
        id_: str,
        *,
        type: str,
        attributes: CategoryAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[CategoryRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Category]:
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
        AsyncHttpResponse[Category]
            Cetegory information updated successfully.
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=CategoryAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=CategoryRelationships, direction="write"
                ),
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Category,
                    parse_obj_as(
                        type_=Category,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_cetegory_parent(
        self,
        id: str,
        *,
        fields: typing.Optional[GetCetegoryParentRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetCetegoryParentResponse]:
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
        AsyncHttpResponse[GetCetegoryParentResponse]
            Specified category resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}/parent",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetCetegoryParentRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetCetegoryParentResponse,
                    parse_obj_as(
                        type_=GetCetegoryParentResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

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
    ) -> AsyncHttpResponse[ListCategoryProductsResponse]:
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
        AsyncHttpResponse[ListCategoryProductsResponse]
            Paginated List of products
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"categories/{encode_path_param(id)}/products",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListCategoryProductsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListCategoryProductsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListCategoryProductsResponse,
                    parse_obj_as(
                        type_=ListCategoryProductsResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
