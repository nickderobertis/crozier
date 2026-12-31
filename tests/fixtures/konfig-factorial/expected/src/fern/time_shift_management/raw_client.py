

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.shift_management import ShiftManagement
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeShiftManagementClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_shifts_from_a_company(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        employee_ids5b5d: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        only_published: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ShiftManagement]]:
        """
        By default, it returns all the shifts for the current week

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Employee ID to find shifts from

        employee_ids5b5d : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employee IDs to find shifts from

        start_at : typing.Optional[str]
            Start date to find shifts from

        end_at : typing.Optional[str]
            End date to find shifts to

        only_published : typing.Optional[bool]
            To return only published shifts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ShiftManagement]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management",
            method="GET",
            params={
                "employee_id": employee_id,
                "employee_ids%5B%5D": employee_ids5b5d,
                "start_at": start_at,
                "end_at": end_at,
                "only_published": only_published,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ShiftManagement],
                    parse_obj_as(
                        type_=typing.List[ShiftManagement],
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

    def create_a_shift(
        self,
        *,
        start_at: str,
        end_at: str,
        employee_id: int,
        notes: typing.Optional[str] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ShiftManagement]:
        """
        Create a shift

        Parameters
        ----------
        start_at : str

        end_at : str

        employee_id : int

        notes : typing.Optional[str]

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShiftManagement]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management",
            method="POST",
            json={
                "start_at": start_at,
                "end_at": end_at,
                "employee_id": employee_id,
                "notes": notes,
                "location_id": location_id,
                "work_area_id": work_area_id,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    def publish_shifts_inside_time_range(
        self,
        *,
        start_at: typing.Optional[str] = OMIT,
        end_at: typing.Optional[str] = OMIT,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        send_notification: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Publish shifts inside time range

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_ids : typing.Optional[typing.Sequence[int]]

        send_notification : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management/publish",
            method="POST",
            json={
                "start_at": start_at,
                "end_at": end_at,
                "employee_ids": employee_ids,
                "send_notification": send_notification,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def update_shift_location(
        self,
        id: str,
        *,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ShiftManagement]:
        """
        Update shift location

        Parameters
        ----------
        id : str
            (Required)

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShiftManagement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}/locations",
            method="PUT",
            json={
                "location_id": location_id,
                "work_area_id": work_area_id,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    def update_shift_notes(
        self, id: str, *, notes: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ShiftManagement]:
        """
        Update shift notes

        Parameters
        ----------
        id : str
            (Required)

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShiftManagement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}/notes",
            method="PUT",
            json={
                "notes": notes,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    def get_shift(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ShiftManagement]:
        """
        Get Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShiftManagement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    def delete_shift(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ShiftManagement]:
        """
        Delete Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ShiftManagement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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


class AsyncRawTimeShiftManagementClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_shifts_from_a_company(
        self,
        *,
        employee_id: typing.Optional[int] = None,
        employee_ids5b5d: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        start_at: typing.Optional[str] = None,
        end_at: typing.Optional[str] = None,
        only_published: typing.Optional[bool] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ShiftManagement]]:
        """
        By default, it returns all the shifts for the current week

        Parameters
        ----------
        employee_id : typing.Optional[int]
            Employee ID to find shifts from

        employee_ids5b5d : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employee IDs to find shifts from

        start_at : typing.Optional[str]
            Start date to find shifts from

        end_at : typing.Optional[str]
            End date to find shifts to

        only_published : typing.Optional[bool]
            To return only published shifts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ShiftManagement]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management",
            method="GET",
            params={
                "employee_id": employee_id,
                "employee_ids%5B%5D": employee_ids5b5d,
                "start_at": start_at,
                "end_at": end_at,
                "only_published": only_published,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ShiftManagement],
                    parse_obj_as(
                        type_=typing.List[ShiftManagement],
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

    async def create_a_shift(
        self,
        *,
        start_at: str,
        end_at: str,
        employee_id: int,
        notes: typing.Optional[str] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ShiftManagement]:
        """
        Create a shift

        Parameters
        ----------
        start_at : str

        end_at : str

        employee_id : int

        notes : typing.Optional[str]

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShiftManagement]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management",
            method="POST",
            json={
                "start_at": start_at,
                "end_at": end_at,
                "employee_id": employee_id,
                "notes": notes,
                "location_id": location_id,
                "work_area_id": work_area_id,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    async def publish_shifts_inside_time_range(
        self,
        *,
        start_at: typing.Optional[str] = OMIT,
        end_at: typing.Optional[str] = OMIT,
        employee_ids: typing.Optional[typing.Sequence[int]] = OMIT,
        send_notification: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Publish shifts inside time range

        Parameters
        ----------
        start_at : typing.Optional[str]

        end_at : typing.Optional[str]

        employee_ids : typing.Optional[typing.Sequence[int]]

        send_notification : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/shifts_management/publish",
            method="POST",
            json={
                "start_at": start_at,
                "end_at": end_at,
                "employee_ids": employee_ids,
                "send_notification": send_notification,
            },
            headers={
                "content-type": "application/json",
            },
            request_options=request_options,
            omit=OMIT,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def update_shift_location(
        self,
        id: str,
        *,
        location_id: typing.Optional[int] = OMIT,
        work_area_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ShiftManagement]:
        """
        Update shift location

        Parameters
        ----------
        id : str
            (Required)

        location_id : typing.Optional[int]

        work_area_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShiftManagement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}/locations",
            method="PUT",
            json={
                "location_id": location_id,
                "work_area_id": work_area_id,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    async def update_shift_notes(
        self, id: str, *, notes: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ShiftManagement]:
        """
        Update shift notes

        Parameters
        ----------
        id : str
            (Required)

        notes : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShiftManagement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}/notes",
            method="PUT",
            json={
                "notes": notes,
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
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    async def get_shift(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ShiftManagement]:
        """
        Get Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShiftManagement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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

    async def delete_shift(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ShiftManagement]:
        """
        Delete Shift

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ShiftManagement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/shifts_management/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ShiftManagement,
                    parse_obj_as(
                        type_=ShiftManagement,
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
