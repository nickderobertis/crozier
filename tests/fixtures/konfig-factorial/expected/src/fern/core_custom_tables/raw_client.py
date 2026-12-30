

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
from ..types.custom_field_v2 import CustomFieldV2
from ..types.custom_resource import CustomResource
from ..types.custom_resource_value import CustomResourceValue
from .types.post_v1core_custom_tables_id_fields_request_custom_field import (
    PostV1CoreCustomTablesIdFieldsRequestCustomField,
)
from .types.post_v1core_custom_tables_id_values_employee_id_request_table_values_item import (
    PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreCustomTablesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_custom_tables(
        self, *, topic_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomResource]]:
        """
        This endpoint allows you to retrieve Custom Tables

        Parameters
        ----------
        topic_name : typing.Optional[str]
            Filters by topic_name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomResource]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/custom/tables",
            method="GET",
            params={
                "topic_name": topic_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomResource],
                    parse_obj_as(
                        type_=typing.List[CustomResource],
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

    def creates_a_custom_table(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomResource]:
        """
        This endpoint is used to create and store custom table

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomResource]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/custom/tables",
            method="POST",
            json={
                "name": name,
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
                    CustomResource,
                    parse_obj_as(
                        type_=CustomResource,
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

    def get_custom_table(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomResource]:
        """
        This endpoint allows you retrieve a Custom Table

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomResource]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomResource,
                    parse_obj_as(
                        type_=CustomResource,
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

    def get_custom_table_fields(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomResourceValue]]:
        """
        This endpoint allows you retrieve Custom Table Values for an employee

        Parameters
        ----------
        id : int
            (Required)

        employee_id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomResourceValue]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id)}/values/{encode_path_param(employee_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomResourceValue],
                    parse_obj_as(
                        type_=typing.List[CustomResourceValue],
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

    def creates_a_custom_table_field(
        self,
        id_path_param: int,
        *,
        id: int,
        custom_field: typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomFieldV2]:
        """
        This endpoint is used to create and store custom fields on custom tables. See custom fields v2 for more information.

        Parameters
        ----------
        id_path_param : int
            Custom Table ID (Required)

        id : int
            The id of the custom table

        custom_field : typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomFieldV2]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id_path_param)}/fields",
            method="POST",
            json={
                "id": id,
                "custom_field": convert_and_respect_annotation_metadata(
                    object_=custom_field, annotation=PostV1CoreCustomTablesIdFieldsRequestCustomField, direction="write"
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
                    CustomFieldV2,
                    parse_obj_as(
                        type_=CustomFieldV2,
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

    def creates_a_custom_table_value(
        self,
        id_path_param: int,
        employee_id: int,
        *,
        id: int,
        emloyee_id: int,
        table_values: typing.Optional[
            typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomResourceValue]:
        """
        This endpoint is used to create and store custom values on custom fields used in custom tables. See custom values for more information.

        Parameters
        ----------
        id_path_param : int
            (Required)

        employee_id : int
            (Required)

        id : int
            The id of the custom table

        emloyee_id : int
            The id of the employee whos custom value we are creating for custom resource

        table_values : typing.Optional[typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomResourceValue]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id_path_param)}/values/{encode_path_param(employee_id)}",
            method="POST",
            json={
                "id": id,
                "emloyee_id": emloyee_id,
                "table_values": convert_and_respect_annotation_metadata(
                    object_=table_values,
                    annotation=typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem],
                    direction="write",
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
                    CustomResourceValue,
                    parse_obj_as(
                        type_=CustomResourceValue,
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


class AsyncRawCoreCustomTablesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_custom_tables(
        self, *, topic_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomResource]]:
        """
        This endpoint allows you to retrieve Custom Tables

        Parameters
        ----------
        topic_name : typing.Optional[str]
            Filters by topic_name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomResource]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/custom/tables",
            method="GET",
            params={
                "topic_name": topic_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomResource],
                    parse_obj_as(
                        type_=typing.List[CustomResource],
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

    async def creates_a_custom_table(
        self, *, name: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomResource]:
        """
        This endpoint is used to create and store custom table

        Parameters
        ----------
        name : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomResource]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/custom/tables",
            method="POST",
            json={
                "name": name,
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
                    CustomResource,
                    parse_obj_as(
                        type_=CustomResource,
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

    async def get_custom_table(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomResource]:
        """
        This endpoint allows you retrieve a Custom Table

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomResource]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomResource,
                    parse_obj_as(
                        type_=CustomResource,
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

    async def get_custom_table_fields(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomResourceValue]]:
        """
        This endpoint allows you retrieve Custom Table Values for an employee

        Parameters
        ----------
        id : int
            (Required)

        employee_id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomResourceValue]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id)}/values/{encode_path_param(employee_id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomResourceValue],
                    parse_obj_as(
                        type_=typing.List[CustomResourceValue],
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

    async def creates_a_custom_table_field(
        self,
        id_path_param: int,
        *,
        id: int,
        custom_field: typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomFieldV2]:
        """
        This endpoint is used to create and store custom fields on custom tables. See custom fields v2 for more information.

        Parameters
        ----------
        id_path_param : int
            Custom Table ID (Required)

        id : int
            The id of the custom table

        custom_field : typing.Optional[PostV1CoreCustomTablesIdFieldsRequestCustomField]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomFieldV2]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id_path_param)}/fields",
            method="POST",
            json={
                "id": id,
                "custom_field": convert_and_respect_annotation_metadata(
                    object_=custom_field, annotation=PostV1CoreCustomTablesIdFieldsRequestCustomField, direction="write"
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
                    CustomFieldV2,
                    parse_obj_as(
                        type_=CustomFieldV2,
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

    async def creates_a_custom_table_value(
        self,
        id_path_param: int,
        employee_id: int,
        *,
        id: int,
        emloyee_id: int,
        table_values: typing.Optional[
            typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]
        ] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomResourceValue]:
        """
        This endpoint is used to create and store custom values on custom fields used in custom tables. See custom values for more information.

        Parameters
        ----------
        id_path_param : int
            (Required)

        employee_id : int
            (Required)

        id : int
            The id of the custom table

        emloyee_id : int
            The id of the employee whos custom value we are creating for custom resource

        table_values : typing.Optional[typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomResourceValue]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/custom/tables/{encode_path_param(id_path_param)}/values/{encode_path_param(employee_id)}",
            method="POST",
            json={
                "id": id,
                "emloyee_id": emloyee_id,
                "table_values": convert_and_respect_annotation_metadata(
                    object_=table_values,
                    annotation=typing.Sequence[PostV1CoreCustomTablesIdValuesEmployeeIdRequestTableValuesItem],
                    direction="write",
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
                    CustomResourceValue,
                    parse_obj_as(
                        type_=CustomResourceValue,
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
