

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
from .types.create_supplier_response import CreateSupplierResponse
from .types.get_supplier_response import GetSupplierResponse
from .types.list_supplier_products_response import ListSupplierProductsResponse
from .types.list_supplier_reviews_response import ListSupplierReviewsResponse
from .types.list_supplier_sales_response import ListSupplierSalesResponse
from .types.list_suppliers_response import ListSuppliersResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawSuppliersClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> HttpResponse[ListSuppliersResponse]:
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
        HttpResponse[ListSuppliersResponse]
            Paginated collection of suppliers
        """
        _response = self._client_wrapper.httpx_client.request(
            "suppliers",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSuppliersRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSuppliersRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSuppliersResponse,
                    parse_obj_as(
                        type_=ListSuppliersResponse,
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

    def create_supplier(
        self,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CreateSupplierResponse]:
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
        HttpResponse[CreateSupplierResponse]
            Supplier created successfully

            The new supplier resource will be returned
        """
        _response = self._client_wrapper.httpx_client.request(
            "suppliers",
            method="POST",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=SupplierAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=SupplierRelationships, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateSupplierResponse,
                    parse_obj_as(
                        type_=CreateSupplierResponse,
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

    def get_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[GetSupplierResponse]:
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
        HttpResponse[GetSupplierResponse]
            specified supplier resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetSupplierRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSupplierResponse,
                    parse_obj_as(
                        type_=GetSupplierResponse,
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

    def delete_supplier(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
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
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}",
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

    def update_supplier(
        self,
        id_: str,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Supplier]:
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
        HttpResponse[Supplier]
            Supplier information updated successfully

            Supplier resource will be returned
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=SupplierAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=SupplierRelationships, direction="write"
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
                    Supplier,
                    parse_obj_as(
                        type_=Supplier,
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
    ) -> HttpResponse[ListSupplierProductsResponse]:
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
        HttpResponse[ListSupplierProductsResponse]
            Paginated List of supplier products
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/products",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierProductsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierProductsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierProductsResponse,
                    parse_obj_as(
                        type_=ListSupplierProductsResponse,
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
    ) -> HttpResponse[ListSupplierSalesResponse]:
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
        HttpResponse[ListSupplierSalesResponse]
            Paginated List of supplier sales
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/sales",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierSalesRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierSalesRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierSalesResponse,
                    parse_obj_as(
                        type_=ListSupplierSalesResponse,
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
    ) -> HttpResponse[ListSupplierReviewsResponse]:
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
        HttpResponse[ListSupplierReviewsResponse]
            Paginated List of supplier reviews
        """
        _response = self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/reviews",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierReviewsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierReviewsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierReviewsResponse,
                    parse_obj_as(
                        type_=ListSupplierReviewsResponse,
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


class AsyncRawSuppliersClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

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
    ) -> AsyncHttpResponse[ListSuppliersResponse]:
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
        AsyncHttpResponse[ListSuppliersResponse]
            Paginated collection of suppliers
        """
        _response = await self._client_wrapper.httpx_client.request(
            "suppliers",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSuppliersRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSuppliersRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSuppliersResponse,
                    parse_obj_as(
                        type_=ListSuppliersResponse,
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

    async def create_supplier(
        self,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CreateSupplierResponse]:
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
        AsyncHttpResponse[CreateSupplierResponse]
            Supplier created successfully

            The new supplier resource will be returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            "suppliers",
            method="POST",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=SupplierAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=SupplierRelationships, direction="write"
                ),
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CreateSupplierResponse,
                    parse_obj_as(
                        type_=CreateSupplierResponse,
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

    async def get_supplier(
        self,
        id: str,
        *,
        fields: typing.Optional[GetSupplierRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[GetSupplierResponse]:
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
        AsyncHttpResponse[GetSupplierResponse]
            specified supplier resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetSupplierRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    GetSupplierResponse,
                    parse_obj_as(
                        type_=GetSupplierResponse,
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

    async def delete_supplier(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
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
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}",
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

    async def update_supplier(
        self,
        id_: str,
        *,
        type: str,
        attributes: SupplierAttributes,
        id: typing.Optional[str] = OMIT,
        relationships: typing.Optional[SupplierRelationships] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Supplier]:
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
        AsyncHttpResponse[Supplier]
            Supplier information updated successfully

            Supplier resource will be returned
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id_)}",
            method="PATCH",
            json={
                "id": id,
                "type": type,
                "attributes": convert_and_respect_annotation_metadata(
                    object_=attributes, annotation=SupplierAttributes, direction="write"
                ),
                "relationships": convert_and_respect_annotation_metadata(
                    object_=relationships, annotation=SupplierRelationships, direction="write"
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
                    Supplier,
                    parse_obj_as(
                        type_=Supplier,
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
    ) -> AsyncHttpResponse[ListSupplierProductsResponse]:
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
        AsyncHttpResponse[ListSupplierProductsResponse]
            Paginated List of supplier products
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/products",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierProductsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierProductsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierProductsResponse,
                    parse_obj_as(
                        type_=ListSupplierProductsResponse,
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
    ) -> AsyncHttpResponse[ListSupplierSalesResponse]:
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
        AsyncHttpResponse[ListSupplierSalesResponse]
            Paginated List of supplier sales
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/sales",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierSalesRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierSalesRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierSalesResponse,
                    parse_obj_as(
                        type_=ListSupplierSalesResponse,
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
    ) -> AsyncHttpResponse[ListSupplierReviewsResponse]:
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
        AsyncHttpResponse[ListSupplierReviewsResponse]
            Paginated List of supplier reviews
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"suppliers/{encode_path_param(id)}/reviews",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListSupplierReviewsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListSupplierReviewsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListSupplierReviewsResponse,
                    parse_obj_as(
                        type_=ListSupplierReviewsResponse,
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
