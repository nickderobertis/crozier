

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.shift import Shift
from .types.post_v1time_shifts_clock_in_request_location_type import PostV1TimeShiftsClockInRequestLocationType
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeAttendanceV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_shifts_time_registries_from_a_company(
        self,
        *,
        year: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Shift]]:
        """
        Get shifts (time registries) from a company

        Parameters
        ----------
        year : typing.Optional[str]
            It should be valid year in the format `YYYY`

        month : typing.Optional[str]
            It should be valid month in the calendar ranging rom `01 to 12`. The month format is `MM`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Shift]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts",
            method="GET",
            params={
                "year": year,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Shift],
                    parse_obj_as(
                        type_=typing.List[Shift],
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

    def clock_in(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV1TimeShiftsClockInRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Shift]:
        """
        Creates a shift (time registry) for the current user with the clock_in time of the request and nil clock_out

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV1TimeShiftsClockInRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Shift]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts/clock_in",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    def clock_out(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Shift]:
        """
        Updates a shift (time registry) for the current user with the clock_out time of the request. It will fail if the user wasn't previously clocked in.

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Shift]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts/clock_out",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
                "observations": observations,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    def toggle(
        self, *, employee_id: int, now: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Shift]:
        """
        Updates a shift (time registry) for the current user with the time of the request. It will clock out if the user wasn't previously clocked in. Else it will clock in.

        Parameters
        ----------
        employee_id : int

        now : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Shift]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts/toggle",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    def update_shift_time_registry(
        self,
        id: str,
        *,
        clock_in: typing.Optional[str] = OMIT,
        clock_out: typing.Optional[str] = OMIT,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Shift]:
        """
        Updates a shift (time registry).

        Parameters
        ----------
        id : str
            (Required)

        clock_in : typing.Optional[str]

        clock_out : typing.Optional[str]

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Shift]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts/{encode_path_param(id)}",
            method="PUT",
            json={
                "clock_in": clock_in,
                "clock_out": clock_out,
                "observations": observations,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    def delete_shift_time_registry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Shift]:
        """
        Delete Shift (time registry)

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Shift]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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


class AsyncRawTimeAttendanceV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_shifts_time_registries_from_a_company(
        self,
        *,
        year: typing.Optional[str] = None,
        month: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Shift]]:
        """
        Get shifts (time registries) from a company

        Parameters
        ----------
        year : typing.Optional[str]
            It should be valid year in the format `YYYY`

        month : typing.Optional[str]
            It should be valid month in the calendar ranging rom `01 to 12`. The month format is `MM`

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Shift]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts",
            method="GET",
            params={
                "year": year,
                "month": month,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Shift],
                    parse_obj_as(
                        type_=typing.List[Shift],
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

    async def clock_in(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        location_type: typing.Optional[PostV1TimeShiftsClockInRequestLocationType] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Shift]:
        """
        Creates a shift (time registry) for the current user with the clock_in time of the request and nil clock_out

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        location_type : typing.Optional[PostV1TimeShiftsClockInRequestLocationType]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Shift]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts/clock_in",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    async def clock_out(
        self,
        *,
        employee_id: int,
        now: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Shift]:
        """
        Updates a shift (time registry) for the current user with the clock_out time of the request. It will fail if the user wasn't previously clocked in.

        Parameters
        ----------
        employee_id : int

        now : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Shift]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts/clock_out",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
                "observations": observations,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    async def toggle(
        self, *, employee_id: int, now: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Shift]:
        """
        Updates a shift (time registry) for the current user with the time of the request. It will clock out if the user wasn't previously clocked in. Else it will clock in.

        Parameters
        ----------
        employee_id : int

        now : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Shift]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts/toggle",
            method="POST",
            json={
                "employee_id": employee_id,
                "now": now,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    async def update_shift_time_registry(
        self,
        id: str,
        *,
        clock_in: typing.Optional[str] = OMIT,
        clock_out: typing.Optional[str] = OMIT,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Shift]:
        """
        Updates a shift (time registry).

        Parameters
        ----------
        id : str
            (Required)

        clock_in : typing.Optional[str]

        clock_out : typing.Optional[str]

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Shift]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts/{encode_path_param(id)}",
            method="PUT",
            json={
                "clock_in": clock_in,
                "clock_out": clock_out,
                "observations": observations,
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
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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

    async def delete_shift_time_registry(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Shift]:
        """
        Delete Shift (time registry)

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Shift]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Shift,
                    parse_obj_as(
                        type_=Shift,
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
