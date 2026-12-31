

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
from ..types.custom_value_v2 import CustomValueV2
from .types.post_v2custom_fields_fields_request_choice_options_item import (
    PostV2CustomFieldsFieldsRequestChoiceOptionsItem,
)
from .types.post_v2custom_fields_fields_request_editable import PostV2CustomFieldsFieldsRequestEditable
from .types.post_v2custom_fields_fields_request_field_type import PostV2CustomFieldsFieldsRequestFieldType
from .types.post_v2custom_fields_fields_request_visible import PostV2CustomFieldsFieldsRequestVisible
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCustomFieldsV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_custom_fields(
        self,
        *,
        id: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        slug_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CustomFieldV2]]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field by its id. For example `T-shirt size` identifier is 4. you can search the custom field by the id 4.
         - label: you can query a field by its label for example `T shirt size`
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter fields that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields by its id instead of its name.

        Parameters
        ----------
        id : typing.Optional[int]

        label : typing.Optional[str]

        slug_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomFieldV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/custom_fields/fields",
            method="GET",
            params={
                "id": id,
                "label": label,
                "slug_id": slug_id,
                "slug_name": slug_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldV2],
                    parse_obj_as(
                        type_=typing.List[CustomFieldV2],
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

    def create_a_custom_field(
        self,
        *,
        label: str,
        slug_name: str,
        field_type: PostV2CustomFieldsFieldsRequestFieldType,
        required: bool,
        editable: PostV2CustomFieldsFieldsRequestEditable,
        visible: PostV2CustomFieldsFieldsRequestVisible,
        min_value: typing.Optional[int] = OMIT,
        max_value: typing.Optional[int] = OMIT,
        choice_options: typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomFieldV2]:
        """
        This endpoint allows you to create custom fields you must provide these parameters
        - label: custom field visible name for example `T shirt size` - slug_name: the resource that you want to save the custom field, for example to save `t-shirt size` field in employee you must use `employees-questions` value - field_type: the kind of field value you want to store: text (input), long text (text area), number (input number) or single choice (select input) - required: You can set if the field is mandatory - visible: You can set the roles can see the field (own, reportees, team leader or everybody) - editable: You can set the roles can edit the field (own, reportees, team leader or everybody) - choice_options: You can provide an array of choices to set the options of a single choice field

        Parameters
        ----------
        label : str

        slug_name : str

        field_type : PostV2CustomFieldsFieldsRequestFieldType

        required : bool

        editable : PostV2CustomFieldsFieldsRequestEditable

        visible : PostV2CustomFieldsFieldsRequestVisible

        min_value : typing.Optional[int]

        max_value : typing.Optional[int]

        choice_options : typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomFieldV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/custom_fields/fields",
            method="POST",
            json={
                "label": label,
                "slug_name": slug_name,
                "field_type": field_type,
                "min_value": min_value,
                "max_value": max_value,
                "required": required,
                "editable": editable,
                "visible": visible,
                "choice_options": convert_and_respect_annotation_metadata(
                    object_=choice_options,
                    annotation=typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem],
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

    def delete_a_custom_field(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomFieldV2]]:
        """
        Delete a custom field by its id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomFieldV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/custom_fields/fields/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldV2],
                    parse_obj_as(
                        type_=typing.List[CustomFieldV2],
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

    def get_custom_field_values(
        self,
        *,
        id: typing.Optional[int] = None,
        slug_id: typing.Optional[int] = None,
        field_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        field_value: typing.Optional[str] = None,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[CustomValueV2]]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field value by its id. For example identity card value `12345678Z` identifier is 4. you can search the custom field by the id 4.
         - value: You can query a field by value. For example an employee have a custom field which is "Computer" and it's value is "PC" you can search it by this value.
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter custom field values that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields values by its slug id instead of its slug name.
         - field_id: You can use the available field id to filter custom field values that belong to this field.
         - employee_ids: You can use the available employee ids to filter custom field values that belong to these employees.

        Parameters
        ----------
        id : typing.Optional[int]

        slug_id : typing.Optional[int]

        field_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        field_value : typing.Optional[str]

        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomValueV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/custom_fields/values",
            method="GET",
            params={
                "id": id,
                "slug_id": slug_id,
                "field_id": field_id,
                "slug_name": slug_name,
                "field_value": field_value,
                "employee_ids[]": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomValueV2],
                    parse_obj_as(
                        type_=typing.List[CustomValueV2],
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

    def update_custom_field_value(
        self, id: int, *, value: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomFieldV2]:
        """
        This endpoint allows you to update custom fields values

        Parameters
        ----------
        id : int
            (Required)

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomFieldV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/custom_fields/values/{encode_path_param(id)}",
            method="PUT",
            json={
                "value": value,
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


class AsyncRawCustomFieldsV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_custom_fields(
        self,
        *,
        id: typing.Optional[int] = None,
        label: typing.Optional[str] = None,
        slug_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CustomFieldV2]]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field by its id. For example `T-shirt size` identifier is 4. you can search the custom field by the id 4.
         - label: you can query a field by its label for example `T shirt size`
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter fields that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields by its id instead of its name.

        Parameters
        ----------
        id : typing.Optional[int]

        label : typing.Optional[str]

        slug_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomFieldV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/custom_fields/fields",
            method="GET",
            params={
                "id": id,
                "label": label,
                "slug_id": slug_id,
                "slug_name": slug_name,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldV2],
                    parse_obj_as(
                        type_=typing.List[CustomFieldV2],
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

    async def create_a_custom_field(
        self,
        *,
        label: str,
        slug_name: str,
        field_type: PostV2CustomFieldsFieldsRequestFieldType,
        required: bool,
        editable: PostV2CustomFieldsFieldsRequestEditable,
        visible: PostV2CustomFieldsFieldsRequestVisible,
        min_value: typing.Optional[int] = OMIT,
        max_value: typing.Optional[int] = OMIT,
        choice_options: typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomFieldV2]:
        """
        This endpoint allows you to create custom fields you must provide these parameters
        - label: custom field visible name for example `T shirt size` - slug_name: the resource that you want to save the custom field, for example to save `t-shirt size` field in employee you must use `employees-questions` value - field_type: the kind of field value you want to store: text (input), long text (text area), number (input number) or single choice (select input) - required: You can set if the field is mandatory - visible: You can set the roles can see the field (own, reportees, team leader or everybody) - editable: You can set the roles can edit the field (own, reportees, team leader or everybody) - choice_options: You can provide an array of choices to set the options of a single choice field

        Parameters
        ----------
        label : str

        slug_name : str

        field_type : PostV2CustomFieldsFieldsRequestFieldType

        required : bool

        editable : PostV2CustomFieldsFieldsRequestEditable

        visible : PostV2CustomFieldsFieldsRequestVisible

        min_value : typing.Optional[int]

        max_value : typing.Optional[int]

        choice_options : typing.Optional[typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem]]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomFieldV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/custom_fields/fields",
            method="POST",
            json={
                "label": label,
                "slug_name": slug_name,
                "field_type": field_type,
                "min_value": min_value,
                "max_value": max_value,
                "required": required,
                "editable": editable,
                "visible": visible,
                "choice_options": convert_and_respect_annotation_metadata(
                    object_=choice_options,
                    annotation=typing.Sequence[PostV2CustomFieldsFieldsRequestChoiceOptionsItem],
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

    async def delete_a_custom_field(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomFieldV2]]:
        """
        Delete a custom field by its id

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomFieldV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/custom_fields/fields/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldV2],
                    parse_obj_as(
                        type_=typing.List[CustomFieldV2],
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

    async def get_custom_field_values(
        self,
        *,
        id: typing.Optional[int] = None,
        slug_id: typing.Optional[int] = None,
        field_id: typing.Optional[int] = None,
        slug_name: typing.Optional[str] = None,
        field_value: typing.Optional[str] = None,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[CustomValueV2]]:
        """
        This endpoint allows you to retrieve custom fields by id, label, slug name, slug name. You receive fields tagged in the response by a slug.
        For now, there is one acceptable slug name:

         - `employees-questions` which refers to fields relating to an employee

         You can filter by:

         - id: You can query a field value by its id. For example identity card value `12345678Z` identifier is 4. you can search the custom field by the id 4.
         - value: You can query a field by value. For example an employee have a custom field which is "Computer" and it's value is "PC" you can search it by this value.
         - slug_name: You can use the available slug `employees-questions` in the `slug_name` field to filter custom field values that belong to this slug.
         - slug_id: It is the identifier of the slug_name. You can use the id of a slug to query custom fields values by its slug id instead of its slug name.
         - field_id: You can use the available field id to filter custom field values that belong to this field.
         - employee_ids: You can use the available employee ids to filter custom field values that belong to these employees.

        Parameters
        ----------
        id : typing.Optional[int]

        slug_id : typing.Optional[int]

        field_id : typing.Optional[int]

        slug_name : typing.Optional[str]

        field_value : typing.Optional[str]

        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomValueV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/custom_fields/values",
            method="GET",
            params={
                "id": id,
                "slug_id": slug_id,
                "field_id": field_id,
                "slug_name": slug_name,
                "field_value": field_value,
                "employee_ids[]": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomValueV2],
                    parse_obj_as(
                        type_=typing.List[CustomValueV2],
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

    async def update_custom_field_value(
        self, id: int, *, value: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomFieldV2]:
        """
        This endpoint allows you to update custom fields values

        Parameters
        ----------
        id : int
            (Required)

        value : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomFieldV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/custom_fields/values/{encode_path_param(id)}",
            method="PUT",
            json={
                "value": value,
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
