

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeBreaksClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def start_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        time_settings_break_configuration_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attendance]:
        """
        Start a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        time_settings_break_configuration_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Attendance]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/breaks/start",
            method="POST",
            json={
                "now": now,
                "employee_id": employee_id,
                "observations": observations,
                "time_settings_break_configuration_id": time_settings_break_configuration_id,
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

    def end_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attendance]:
        """
        End a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Attendance]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/breaks/end",
            method="POST",
            json={
                "now": now,
                "employee_id": employee_id,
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

    def create_a_break(
        self,
        *,
        employee_id: int,
        break_start: str,
        break_end: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Attendance]:
        """
        Creates a break with the break_start and break_end time

        Parameters
        ----------
        employee_id : int

        break_start : str

        break_end : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Attendance]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/breaks",
            method="POST",
            json={
                "employee_id": employee_id,
                "break_start": break_start,
                "break_end": break_end,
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


class AsyncRawTimeBreaksClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def start_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        time_settings_break_configuration_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attendance]:
        """
        Start a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        time_settings_break_configuration_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Attendance]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/breaks/start",
            method="POST",
            json={
                "now": now,
                "employee_id": employee_id,
                "observations": observations,
                "time_settings_break_configuration_id": time_settings_break_configuration_id,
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

    async def end_a_break(
        self,
        *,
        now: str,
        employee_id: int,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attendance]:
        """
        End a break

        Parameters
        ----------
        now : str

        employee_id : int

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Attendance]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/breaks/end",
            method="POST",
            json={
                "now": now,
                "employee_id": employee_id,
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

    async def create_a_break(
        self,
        *,
        employee_id: int,
        break_start: str,
        break_end: str,
        observations: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Attendance]:
        """
        Creates a break with the break_start and break_end time

        Parameters
        ----------
        employee_id : int

        break_start : str

        break_end : str

        observations : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Attendance]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/breaks",
            method="POST",
            json={
                "employee_id": employee_id,
                "break_start": break_start,
                "break_end": break_end,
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
