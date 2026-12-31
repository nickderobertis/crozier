

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.custom_field import CustomField
from ..types.custom_value import CustomValue
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreCustomFieldsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_custom_fields(
        self, *, field_group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomField]]:
        """
        This endpoint allows you to fetch a collection of custom fields. The fields you receive in the response are governed by the `field_group` you supply in the body of your request.
        For now, there are 2 acceptable field groups:

         - `employees-questions` which refers to fields relating to an employee

         - `time-tracking-projects` which refers to fields relating to time tracking data

         - `contract-versions` which refers to fields relating to employee contract versions

        Parameters
        ----------
        field_group : str
            Available options: employees-questions (Employee's fields) time-tracking-projects (Shift's project)' contract-versions (Contract versions)'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomField]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/custom_fields",
            method="GET",
            params={
                "field_group": field_group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomField],
                    parse_obj_as(
                        type_=typing.List[CustomField],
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

    def given_a_custom_field_get_the_value_for_a_specific_instance(
        self, *, field_id: int, instance_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomValue]:
        """
        Given a custom field, get the value for a specific instance

        Parameters
        ----------
        field_id : int
            Field Id

        instance_id : int
            Id of the model instance associated to the field

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomValue]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/custom_fields/values",
            method="GET",
            params={
                "field_id": field_id,
                "instance_id": instance_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomValue,
                    parse_obj_as(
                        type_=CustomValue,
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

    def create_a_value_for_a_custom_field(
        self, *, field_id: int, instance_id: int, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[CustomValue]:
        """
        As described, a `Custom Field Value` can be thought of as an answer/response to a `Custom Field` these answers/responses belong to the entity that inputed the values e.g. an employee who answered the t-shirt size question by filling it out in their factorial dashboard.
        This endpoint allows you to create values for custom fields. It requires an `instance_id` which refers to the `id` of the entity that owns this `Custom Value` e.g. an Employee for which the `employee_id` will correspond to the `instance_id`. It also requires a `field_id` to reference the `Custom Field` which this value is related to.
        You can think of `Custom Fields` and `Custom Values` as questions and answers.

        Parameters
        ----------
        field_id : int
            The id of the field this value belongs to

        instance_id : int
            The id of the entity that 'created' this value e.g. an employee who fills out the answer to a question

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomValue]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/custom_fields/values",
            method="POST",
            params={
                "field_id": field_id,
                "instance_id": instance_id,
            },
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
                    CustomValue,
                    parse_obj_as(
                        type_=CustomValue,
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


class AsyncRawCoreCustomFieldsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_custom_fields(
        self, *, field_group: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomField]]:
        """
        This endpoint allows you to fetch a collection of custom fields. The fields you receive in the response are governed by the `field_group` you supply in the body of your request.
        For now, there are 2 acceptable field groups:

         - `employees-questions` which refers to fields relating to an employee

         - `time-tracking-projects` which refers to fields relating to time tracking data

         - `contract-versions` which refers to fields relating to employee contract versions

        Parameters
        ----------
        field_group : str
            Available options: employees-questions (Employee's fields) time-tracking-projects (Shift's project)' contract-versions (Contract versions)'

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomField]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/custom_fields",
            method="GET",
            params={
                "field_group": field_group,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomField],
                    parse_obj_as(
                        type_=typing.List[CustomField],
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

    async def given_a_custom_field_get_the_value_for_a_specific_instance(
        self, *, field_id: int, instance_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomValue]:
        """
        Given a custom field, get the value for a specific instance

        Parameters
        ----------
        field_id : int
            Field Id

        instance_id : int
            Id of the model instance associated to the field

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomValue]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/custom_fields/values",
            method="GET",
            params={
                "field_id": field_id,
                "instance_id": instance_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    CustomValue,
                    parse_obj_as(
                        type_=CustomValue,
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

    async def create_a_value_for_a_custom_field(
        self, *, field_id: int, instance_id: int, value: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[CustomValue]:
        """
        As described, a `Custom Field Value` can be thought of as an answer/response to a `Custom Field` these answers/responses belong to the entity that inputed the values e.g. an employee who answered the t-shirt size question by filling it out in their factorial dashboard.
        This endpoint allows you to create values for custom fields. It requires an `instance_id` which refers to the `id` of the entity that owns this `Custom Value` e.g. an Employee for which the `employee_id` will correspond to the `instance_id`. It also requires a `field_id` to reference the `Custom Field` which this value is related to.
        You can think of `Custom Fields` and `Custom Values` as questions and answers.

        Parameters
        ----------
        field_id : int
            The id of the field this value belongs to

        instance_id : int
            The id of the entity that 'created' this value e.g. an employee who fills out the answer to a question

        value : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomValue]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/custom_fields/values",
            method="POST",
            params={
                "field_id": field_id,
                "instance_id": instance_id,
            },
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
                    CustomValue,
                    parse_obj_as(
                        type_=CustomValue,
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
