

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from .types.post_v2time_attendance_request_location_type import PostV2TimeAttendanceRequestLocationType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeAttendanceV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_attendance_from_a_company(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        date_from: typing.Optional[str] = None,
        date_to: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Attendance]]:
        """
        Get attendance from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        date_from : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        date_to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Attendance]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/time/attendance",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
                "date_from": date_from,
                "date_to": date_to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Attendance],
                    parse_obj_as(
                        type_=typing.List[Attendance],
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

    def create_attendance(
        self,
        *,
        employee_id: int,
        clock_in: str,
        clock_out: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV2TimeAttendanceRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attendance]:
        """
        Creates Attendance

        Parameters
        ----------
        employee_id : int

        clock_in : str

        clock_out : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV2TimeAttendanceRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Attendance]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/time/attendance",
            method="POST",
            json={
                "employee_id": employee_id,
                "clock_in": clock_in,
                "clock_out": clock_out,
                "observations": observations,
                "location_type": location_type,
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
                    Attendance,
                    parse_obj_as(
                        type_=Attendance,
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


class AsyncRawTimeAttendanceV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_attendance_from_a_company(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        date_from: typing.Optional[str] = None,
        date_to: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Attendance]]:
        """
        Get attendance from a company

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        date_from : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        date_to : typing.Optional[str]
            It should be a valid date following the format YYYY-MM-DD

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Attendance]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/time/attendance",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
                "date_from": date_from,
                "date_to": date_to,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Attendance],
                    parse_obj_as(
                        type_=typing.List[Attendance],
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

    async def create_attendance(
        self,
        *,
        employee_id: int,
        clock_in: str,
        clock_out: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV2TimeAttendanceRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attendance]:
        """
        Creates Attendance

        Parameters
        ----------
        employee_id : int

        clock_in : str

        clock_out : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV2TimeAttendanceRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Attendance]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/time/attendance",
            method="POST",
            json={
                "employee_id": employee_id,
                "clock_in": clock_in,
                "clock_out": clock_out,
                "observations": observations,
                "location_type": location_type,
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
                    Attendance,
                    parse_obj_as(
                        type_=Attendance,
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
