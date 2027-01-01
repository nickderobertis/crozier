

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
from ..types.get_permissions_request_fields import GetPermissionsRequestFields
from ..types.list_permissions_request_fields import ListPermissionsRequestFields
from ..types.list_permissions_request_filter import ListPermissionsRequestFilter
from ..types.permission import Permission
from .types.list_permissions_response import ListPermissionsResponse
from pydantic import ValidationError


class RawPermissionsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def list_permissions(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListPermissionsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListPermissionsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ListPermissionsResponse]:
        """
        List all permissions

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListPermissionsRequestFields]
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

        filter : typing.Optional[ListPermissionsRequestFilter]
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
        HttpResponse[ListPermissionsResponse]
            Paginated List of permissions
        """
        _response = self._client_wrapper.httpx_client.request(
            "permissions",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListPermissionsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListPermissionsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListPermissionsResponse,
                    parse_obj_as(
                        type_=ListPermissionsResponse,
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

    def get_permissions(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPermissionsRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Permission]:
        """
        Get details about single user

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPermissionsRequestFields]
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
        HttpResponse[Permission]
            Specified permission resource
        """
        _response = self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetPermissionsRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Permission,
                    parse_obj_as(
                        type_=Permission,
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


class AsyncRawPermissionsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def list_permissions(
        self,
        *,
        page: typing.Optional[float] = None,
        fields: typing.Optional[ListPermissionsRequestFields] = None,
        include: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        sort: typing.Optional[typing.Union[str, typing.Sequence[str]]] = None,
        filter: typing.Optional[ListPermissionsRequestFilter] = None,
        limit: typing.Optional[float] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ListPermissionsResponse]:
        """
        List all permissions

        Parameters
        ----------
        page : typing.Optional[float]
            Page number for a paginated collection of resources

        fields : typing.Optional[ListPermissionsRequestFields]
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

        filter : typing.Optional[ListPermissionsRequestFilter]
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
        AsyncHttpResponse[ListPermissionsResponse]
            Paginated List of permissions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "permissions",
            method="GET",
            params={
                "page": page,
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=ListPermissionsRequestFields, direction="write"
                ),
                "include": ",".join(map(str, include)) if isinstance(include, (list, tuple, set)) else include,
                "sort": ",".join(map(str, sort)) if isinstance(sort, (list, tuple, set)) else sort,
                "filter": convert_and_respect_annotation_metadata(
                    object_=filter, annotation=ListPermissionsRequestFilter, direction="write"
                ),
                "limit": limit,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ListPermissionsResponse,
                    parse_obj_as(
                        type_=ListPermissionsResponse,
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

    async def get_permissions(
        self,
        id: str,
        *,
        fields: typing.Optional[GetPermissionsRequestFields] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Permission]:
        """
        Get details about single user

        Parameters
        ----------
        id : str
            Resource unique identifier

        fields : typing.Optional[GetPermissionsRequestFields]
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
        AsyncHttpResponse[Permission]
            Specified permission resource
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"permissions/{encode_path_param(id)}",
            method="GET",
            params={
                "fields": convert_and_respect_annotation_metadata(
                    object_=fields, annotation=GetPermissionsRequestFields, direction="write"
                ),
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Permission,
                    parse_obj_as(
                        type_=Permission,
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
