

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.webhook_v2 import WebhookV2
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreWebhooksV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[WebhookV2]]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[WebhookV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/webhooks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WebhookV2],
                    parse_obj_as(
                        type_=typing.List[WebhookV2],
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
        self,
        *,
        subscription_type: str,
        target_url: str,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[WebhookV2]]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Subscription Type** | **Information** |
        | --- | --- |
        | Authentication::Events::AccessInvited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | Employees::Events::EmployeeCreated | When creating a new employee, after submitting the form, this event gets triggered. |
        | Employees::Events::EmployeeUpdated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | Employees::Events::EmployeeTerminated | When terminating an employee, after submitting the form, this event gets triggered |
        | Employees::Events::EmployeeUnterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | Attendance::Events::ClockIn | When the user clocks in and starts the timer, this event is triggered. |
        | Attendance::Events::ClockOut | When the user clocks out and stops the timer, this event is triggered |
        | Attendance::Events::AttendanceShiftCreated | When the user creates a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftUpdated | When the user edits a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftDeleted | When the user deletes a shift, this event is triggered |
        | Ats::Events::ApplicationCreated | When a candidate applies for a posting. |
        | Ats::Events::ApplicationUpdated | When a candidates application for a posting suffers changes. |
        | Ats::Events::JobPostingCreated | When a job posting is created. |
        | Ats::Events::JobPostingUpdated | When a job posting is updated. |
        | Ats::Events::JobPostingDeleted | When a job posting is deleted. |
        | Timeoff::Events::LeaveCreated | When a Timeoff Leave is created. |
        | Timeoff::Events::LeaveDestroyed | When a Timeoff Leave is destroyed. |
        | Timeoff::Events::LeaveUpdated | When a Timeoff Leave suffers any changes. |
        | Timeoff::Events::LeaveApproved | When a Timeoff Leave is explicitly approved. |
        | Timeoff::Events::LeaveRejected | When a Timeoff Leave is rejected. |
        | Documents::Events::Created | When a document is created. |
        | Tasks::Events::Created | When a task is created. |
        | Contracts::Events::ContractVersionCreated | When a contract version is created. |
        | Payroll::Events::SupplementCreated | When a payroll supplement is created. |
        | Payroll::Events::SupplementUpdated | When a payroll supplement is updated. |
        | Payroll::Events::SupplementDeleted | When a payroll supplement is deleted. |

        Parameters
        ----------
        subscription_type : str

        target_url : str

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[WebhookV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/webhooks",
            method="POST",
            json={
                "subscription_type": subscription_type,
                "target_url": target_url,
                "name": name,
                "challenge": challenge,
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
                    typing.List[WebhookV2],
                    parse_obj_as(
                        type_=typing.List[WebhookV2],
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

    def update_a_webhook(
        self,
        id: str,
        *,
        target_url: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[WebhookV2]:
        """
        Update a Webook

        Parameters
        ----------
        id : str
            (Required)

        target_url : typing.Optional[str]

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WebhookV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/webhooks/{encode_path_param(id)}",
            method="PUT",
            json={
                "target_url": target_url,
                "name": name,
                "challenge": challenge,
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
                    WebhookV2,
                    parse_obj_as(
                        type_=WebhookV2,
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
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[WebhookV2]:
        """
        Delete a Webook

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[WebhookV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/webhooks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WebhookV2,
                    parse_obj_as(
                        type_=WebhookV2,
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


class AsyncRawCoreWebhooksV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_a_list_of_all_subscribed_webhooks_for_current_user(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[WebhookV2]]:
        """
        Get a list of all subscribed webhooks for current user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[WebhookV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/webhooks",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[WebhookV2],
                    parse_obj_as(
                        type_=typing.List[WebhookV2],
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
        self,
        *,
        subscription_type: str,
        target_url: str,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[WebhookV2]]:
        """
        > Creates a subscription for a determined webhook type. If webhook already exists, it just changes the target_url.

         ## Webhooks Types

        | **Subscription Type** | **Information** |
        | --- | --- |
        | Authentication::Events::AccessInvited | When creating a new employee, optionally you can send an invitation to create an account in Factorial. If you send an invitation, this event gets triggered. |
        | Employees::Events::EmployeeCreated | When creating a new employee, after submitting the form, this event gets triggered. |
        | Employees::Events::EmployeeUpdated| When updating personal protected employee information such has birthday, this event gets triggered. |
        | Employees::Events::EmployeeTerminated | When terminating an employee, after submitting the form, this event gets triggered |
        | Employees::Events::EmployeeUnterminated | When un terminating an employee, after submitting the form, this event gets triggered |
        | Attendance::Events::ClockIn | When the user clocks in and starts the timer, this event is triggered. |
        | Attendance::Events::ClockOut | When the user clocks out and stops the timer, this event is triggered |
        | Attendance::Events::AttendanceShiftCreated | When the user creates a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftUpdated | When the user edits a shift, this event is triggered |
        | Attendance::Events::AttendanceShiftDeleted | When the user deletes a shift, this event is triggered |
        | Ats::Events::ApplicationCreated | When a candidate applies for a posting. |
        | Ats::Events::ApplicationUpdated | When a candidates application for a posting suffers changes. |
        | Ats::Events::JobPostingCreated | When a job posting is created. |
        | Ats::Events::JobPostingUpdated | When a job posting is updated. |
        | Ats::Events::JobPostingDeleted | When a job posting is deleted. |
        | Timeoff::Events::LeaveCreated | When a Timeoff Leave is created. |
        | Timeoff::Events::LeaveDestroyed | When a Timeoff Leave is destroyed. |
        | Timeoff::Events::LeaveUpdated | When a Timeoff Leave suffers any changes. |
        | Timeoff::Events::LeaveApproved | When a Timeoff Leave is explicitly approved. |
        | Timeoff::Events::LeaveRejected | When a Timeoff Leave is rejected. |
        | Documents::Events::Created | When a document is created. |
        | Tasks::Events::Created | When a task is created. |
        | Contracts::Events::ContractVersionCreated | When a contract version is created. |
        | Payroll::Events::SupplementCreated | When a payroll supplement is created. |
        | Payroll::Events::SupplementUpdated | When a payroll supplement is updated. |
        | Payroll::Events::SupplementDeleted | When a payroll supplement is deleted. |

        Parameters
        ----------
        subscription_type : str

        target_url : str

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[WebhookV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/webhooks",
            method="POST",
            json={
                "subscription_type": subscription_type,
                "target_url": target_url,
                "name": name,
                "challenge": challenge,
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
                    typing.List[WebhookV2],
                    parse_obj_as(
                        type_=typing.List[WebhookV2],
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

    async def update_a_webhook(
        self,
        id: str,
        *,
        target_url: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        challenge: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[WebhookV2]:
        """
        Update a Webook

        Parameters
        ----------
        id : str
            (Required)

        target_url : typing.Optional[str]

        name : typing.Optional[str]

        challenge : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WebhookV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/webhooks/{encode_path_param(id)}",
            method="PUT",
            json={
                "target_url": target_url,
                "name": name,
                "challenge": challenge,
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
                    WebhookV2,
                    parse_obj_as(
                        type_=WebhookV2,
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
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[WebhookV2]:
        """
        Delete a Webook

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[WebhookV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/webhooks/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    WebhookV2,
                    parse_obj_as(
                        type_=WebhookV2,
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
