

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.leave_type import LeaveType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeLeaveTypesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_leave_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[LeaveType]]:
        """
        Get Leave types from a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LeaveType]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/leave_types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LeaveType],
                    parse_obj_as(
                        type_=typing.List[LeaveType],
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

    def create_a_leave_type(
        self,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeaveType]:
        """
        Create a Leave Type

        Parameters
        ----------
        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaveType]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/leave_types",
            method="POST",
            json={
                "name": name,
                "color": color,
                "accrues": accrues,
                "active": active,
                "approval_required": approval_required,
                "attachment": attachment,
                "visibility": visibility,
                "workable": workable,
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
                    LeaveType,
                    parse_obj_as(
                        type_=LeaveType,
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

    def update_a_leave_type(
        self,
        id: str,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeaveType]:
        """
        Update a Leave Type

        Parameters
        ----------
        id : str
            (Required)

        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaveType]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/leave_types/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "color": color,
                "accrues": accrues,
                "active": active,
                "approval_required": approval_required,
                "attachment": attachment,
                "visibility": visibility,
                "workable": workable,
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
                    LeaveType,
                    parse_obj_as(
                        type_=LeaveType,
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


class AsyncRawTimeLeaveTypesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_leave_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[LeaveType]]:
        """
        Get Leave types from a company

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LeaveType]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/leave_types",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LeaveType],
                    parse_obj_as(
                        type_=typing.List[LeaveType],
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

    async def create_a_leave_type(
        self,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeaveType]:
        """
        Create a Leave Type

        Parameters
        ----------
        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaveType]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/leave_types",
            method="POST",
            json={
                "name": name,
                "color": color,
                "accrues": accrues,
                "active": active,
                "approval_required": approval_required,
                "attachment": attachment,
                "visibility": visibility,
                "workable": workable,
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
                    LeaveType,
                    parse_obj_as(
                        type_=LeaveType,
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

    async def update_a_leave_type(
        self,
        id: str,
        *,
        name: str,
        color: str,
        accrues: typing.Optional[bool] = OMIT,
        active: typing.Optional[bool] = OMIT,
        approval_required: typing.Optional[bool] = OMIT,
        attachment: typing.Optional[bool] = OMIT,
        visibility: typing.Optional[bool] = OMIT,
        workable: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeaveType]:
        """
        Update a Leave Type

        Parameters
        ----------
        id : str
            (Required)

        name : str

        color : str

        accrues : typing.Optional[bool]

        active : typing.Optional[bool]

        approval_required : typing.Optional[bool]

        attachment : typing.Optional[bool]

        visibility : typing.Optional[bool]

        workable : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaveType]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/leave_types/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "color": color,
                "accrues": accrues,
                "active": active,
                "approval_required": approval_required,
                "attachment": attachment,
                "visibility": visibility,
                "workable": workable,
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
                    LeaveType,
                    parse_obj_as(
                        type_=LeaveType,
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
