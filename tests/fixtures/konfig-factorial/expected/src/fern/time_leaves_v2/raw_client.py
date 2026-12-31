

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.leave import Leave
from ..types.leave_v2 import LeaveV2
from .types.post_v2time_leaves_request_half_day import PostV2TimeLeavesRequestHalfDay
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeLeavesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_leaves(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        leave_type_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        from_: typing.Optional[str] = None,
        to: typing.Optional[str] = None,
        include_leave_type: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[LeaveV2]]:
        """
        Get Leaves from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        leave_type_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Leave type id array

        from_ : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        include_leave_type : typing.Optional[bool]
            Include leave type name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[LeaveV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/time/leaves",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
                "leave_type_ids[]": leave_type_ids,
                "from": from_,
                "to": to,
                "include_leave_type": include_leave_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LeaveV2],
                    parse_obj_as(
                        type_=typing.List[LeaveV2],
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

    def create_a_leave(
        self,
        *,
        start_on: str,
        finish_on: str,
        employee_id: int,
        leave_type_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PostV2TimeLeavesRequestHalfDay] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hours_amount_in_cents: typing.Optional[int] = OMIT,
        medical_leave_type: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        medical_discharge_reason: typing.Optional[str] = OMIT,
        colegiate_number: typing.Optional[int] = OMIT,
        has_previous_relapse: typing.Optional[bool] = OMIT,
        relapse_leave_id: typing.Optional[int] = OMIT,
        relapse_on: typing.Optional[str] = OMIT,
        accident_on: typing.Optional[str] = OMIT,
        paternity_birth_on: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Leave]:
        """
        Creates a Leave

        Parameters
        ----------
        start_on : str

        finish_on : str

        employee_id : int

        leave_type_id : typing.Optional[int]

        description : typing.Optional[str]

        half_day : typing.Optional[PostV2TimeLeavesRequestHalfDay]

        start_time : typing.Optional[str]

        hours_amount_in_cents : typing.Optional[int]

        medical_leave_type : typing.Optional[int]

        effective_on : typing.Optional[str]

        medical_discharge_reason : typing.Optional[str]

        colegiate_number : typing.Optional[int]

        has_previous_relapse : typing.Optional[bool]

        relapse_leave_id : typing.Optional[int]

        relapse_on : typing.Optional[str]

        accident_on : typing.Optional[str]

        paternity_birth_on : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Leave]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/time/leaves",
            method="POST",
            json={
                "start_on": start_on,
                "finish_on": finish_on,
                "employee_id": employee_id,
                "leave_type_id": leave_type_id,
                "description": description,
                "half_day": half_day,
                "start_time": start_time,
                "hours_amount_in_cents": hours_amount_in_cents,
                "medical_leave_type": medical_leave_type,
                "effective_on": effective_on,
                "medical_discharge_reason": medical_discharge_reason,
                "colegiate_number": colegiate_number,
                "has_previous_relapse": has_previous_relapse,
                "relapse_leave_id": relapse_leave_id,
                "relapse_on": relapse_on,
                "accident_on": accident_on,
                "paternity_birth_on": paternity_birth_on,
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
                    Leave,
                    parse_obj_as(
                        type_=Leave,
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

    def get_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LeaveV2]:
        """
        Get a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaveV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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

    def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[str] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hour_amount_in_cents: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[LeaveV2]:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[str]

        start_on : typing.Optional[str]

        start_time : typing.Optional[str]

        hour_amount_in_cents : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaveV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "employee_id": employee_id,
                "finish_on": finish_on,
                "start_on": start_on,
                "start_time": start_time,
                "hour_amount_in_cents": hour_amount_in_cents,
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
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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

    def delete_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[LeaveV2]:
        """
        Delete a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[LeaveV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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


class AsyncRawTimeLeavesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_leaves(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        leave_type_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        from_: typing.Optional[str] = None,
        to: typing.Optional[str] = None,
        include_leave_type: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[LeaveV2]]:
        """
        Get Leaves from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        leave_type_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Leave type id array

        from_ : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        include_leave_type : typing.Optional[bool]
            Include leave type name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[LeaveV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/time/leaves",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
                "leave_type_ids[]": leave_type_ids,
                "from": from_,
                "to": to,
                "include_leave_type": include_leave_type,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[LeaveV2],
                    parse_obj_as(
                        type_=typing.List[LeaveV2],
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

    async def create_a_leave(
        self,
        *,
        start_on: str,
        finish_on: str,
        employee_id: int,
        leave_type_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PostV2TimeLeavesRequestHalfDay] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hours_amount_in_cents: typing.Optional[int] = OMIT,
        medical_leave_type: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        medical_discharge_reason: typing.Optional[str] = OMIT,
        colegiate_number: typing.Optional[int] = OMIT,
        has_previous_relapse: typing.Optional[bool] = OMIT,
        relapse_leave_id: typing.Optional[int] = OMIT,
        relapse_on: typing.Optional[str] = OMIT,
        accident_on: typing.Optional[str] = OMIT,
        paternity_birth_on: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Leave]:
        """
        Creates a Leave

        Parameters
        ----------
        start_on : str

        finish_on : str

        employee_id : int

        leave_type_id : typing.Optional[int]

        description : typing.Optional[str]

        half_day : typing.Optional[PostV2TimeLeavesRequestHalfDay]

        start_time : typing.Optional[str]

        hours_amount_in_cents : typing.Optional[int]

        medical_leave_type : typing.Optional[int]

        effective_on : typing.Optional[str]

        medical_discharge_reason : typing.Optional[str]

        colegiate_number : typing.Optional[int]

        has_previous_relapse : typing.Optional[bool]

        relapse_leave_id : typing.Optional[int]

        relapse_on : typing.Optional[str]

        accident_on : typing.Optional[str]

        paternity_birth_on : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Leave]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/time/leaves",
            method="POST",
            json={
                "start_on": start_on,
                "finish_on": finish_on,
                "employee_id": employee_id,
                "leave_type_id": leave_type_id,
                "description": description,
                "half_day": half_day,
                "start_time": start_time,
                "hours_amount_in_cents": hours_amount_in_cents,
                "medical_leave_type": medical_leave_type,
                "effective_on": effective_on,
                "medical_discharge_reason": medical_discharge_reason,
                "colegiate_number": colegiate_number,
                "has_previous_relapse": has_previous_relapse,
                "relapse_leave_id": relapse_leave_id,
                "relapse_on": relapse_on,
                "accident_on": accident_on,
                "paternity_birth_on": paternity_birth_on,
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
                    Leave,
                    parse_obj_as(
                        type_=Leave,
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

    async def get_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LeaveV2]:
        """
        Get a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaveV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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

    async def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[str] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        start_time: typing.Optional[str] = OMIT,
        hour_amount_in_cents: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[LeaveV2]:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[str]

        start_on : typing.Optional[str]

        start_time : typing.Optional[str]

        hour_amount_in_cents : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaveV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "employee_id": employee_id,
                "finish_on": finish_on,
                "start_on": start_on,
                "start_time": start_time,
                "hour_amount_in_cents": hour_amount_in_cents,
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
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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

    async def delete_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[LeaveV2]:
        """
        Delete a Leave by ID

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[LeaveV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/time/leaves/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    LeaveV2,
                    parse_obj_as(
                        type_=LeaveV2,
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
