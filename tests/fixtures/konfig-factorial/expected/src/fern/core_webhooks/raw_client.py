

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.webhook import Webhook
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreWebhooksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Webhook]]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Webhook]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/webhooks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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

    def create_a_webhook(
        self, *, type: str, target_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Webhook]]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Type** | **Information** |
        | --- | --- |
        | employee_invited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | employee_created | When creating a new employee, after submitting the form, this event gets triggered. |
        | employee_updated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | employee_terminated | When terminating an employee, after submitting the form, this event gets triggered |
        | employee_unterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | attendance_clockin | When the user clocks in and starts the timer, this event is triggered. |
        | attendance_clockout | When the user clocks out and stops the timer, this event is triggered |
        | attendance_shift_created | When the user creates a shift, this event is triggered |
        | attendance_shift_updated | When the user edits a shift, this event is triggered |
        | attendance_shift_deleted | When the user deletes a shift, this event is triggered |
        | ats_application_created | When a candidate applies for a posting. |
        | ats_application_updated | When a candidates application for a posting suffers changes. |
        | ats_job_posting_created | When a job posting is created. |
        | ats_job_posting_updated | When a job posting is updated. |
        | ats_job_posting_deleted | When a job posting is deleted. |
        | timeoff_leave_created | When a Timeoff Leave is created. |
        | timeoff_leave_destroyed | When a Timeoff Leave is destroyed. |
        | timeoff_leave_updated | When a Timeoff Leave suffers any changes. |
        | timeoff_leave_approved | When a Timeoff Leave is explicitly approved. |
        | timeoff_leave_rejected | When a Timeoff Leave is rejected. |
        | shift_management_shift_destroyed | When a single Shift Management Shift is destroyed. |
        | shift_management_shift_bulk_destroyed | When Shift Management Shifts are destroyed in bulk. |
        | document_created | When a document is created. |
        | task_created | When a task is created. |
        | contract_version_created | When a contract version is created. |

        Parameters
        ----------
        type : str

        target_url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Webhook]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/core/webhooks",
            method="POST",
            json={
                "type": type,
                "target_url": target_url,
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
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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

    def delete_a_webhook(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Webhook]]:
        """
        Delete a Webhook

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Webhook]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/core/webhooks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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


class AsyncRawCoreWebhooksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Webhook]]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Webhook]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/webhooks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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

    async def create_a_webhook(
        self, *, type: str, target_url: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Webhook]]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Type** | **Information** |
        | --- | --- |
        | employee_invited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | employee_created | When creating a new employee, after submitting the form, this event gets triggered. |
        | employee_updated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | employee_terminated | When terminating an employee, after submitting the form, this event gets triggered |
        | employee_unterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | attendance_clockin | When the user clocks in and starts the timer, this event is triggered. |
        | attendance_clockout | When the user clocks out and stops the timer, this event is triggered |
        | attendance_shift_created | When the user creates a shift, this event is triggered |
        | attendance_shift_updated | When the user edits a shift, this event is triggered |
        | attendance_shift_deleted | When the user deletes a shift, this event is triggered |
        | ats_application_created | When a candidate applies for a posting. |
        | ats_application_updated | When a candidates application for a posting suffers changes. |
        | ats_job_posting_created | When a job posting is created. |
        | ats_job_posting_updated | When a job posting is updated. |
        | ats_job_posting_deleted | When a job posting is deleted. |
        | timeoff_leave_created | When a Timeoff Leave is created. |
        | timeoff_leave_destroyed | When a Timeoff Leave is destroyed. |
        | timeoff_leave_updated | When a Timeoff Leave suffers any changes. |
        | timeoff_leave_approved | When a Timeoff Leave is explicitly approved. |
        | timeoff_leave_rejected | When a Timeoff Leave is rejected. |
        | shift_management_shift_destroyed | When a single Shift Management Shift is destroyed. |
        | shift_management_shift_bulk_destroyed | When Shift Management Shifts are destroyed in bulk. |
        | document_created | When a document is created. |
        | task_created | When a task is created. |
        | contract_version_created | When a contract version is created. |

        Parameters
        ----------
        type : str

        target_url : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Webhook]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/core/webhooks",
            method="POST",
            json={
                "type": type,
                "target_url": target_url,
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
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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

    async def delete_a_webhook(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Webhook]]:
        """
        Delete a Webhook

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Webhook]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/core/webhooks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Webhook],
                    parse_obj_as(
                        type_=typing.List[Webhook],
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
