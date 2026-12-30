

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
from .types.post_v1time_leaves_request_half_day import PostV1TimeLeavesRequestHalfDay
from .types.put_v1time_leaves_id_request_half_day import PutV1TimeLeavesIdRequestHalfDay
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawTimeLeavesV1Client:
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
    ) -> HttpResponse[typing.List[Leave]]:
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
        HttpResponse[typing.List[Leave]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/leaves",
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
                    typing.List[Leave],
                    parse_obj_as(
                        type_=typing.List[Leave],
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
        half_day: typing.Optional[PostV1TimeLeavesRequestHalfDay] = OMIT,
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

        half_day : typing.Optional[PostV1TimeLeavesRequestHalfDay]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Leave]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/time/leaves",
            method="POST",
            json={
                "start_on": start_on,
                "finish_on": finish_on,
                "employee_id": employee_id,
                "leave_type_id": leave_type_id,
                "description": description,
                "half_day": half_day,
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
    ) -> HttpResponse[Leave]:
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
        HttpResponse[Leave]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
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

    def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[int] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PutV1TimeLeavesIdRequestHalfDay] = OMIT,
        leave_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Leave]:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[int]

        start_on : typing.Optional[str]

        half_day : typing.Optional[PutV1TimeLeavesIdRequestHalfDay]

        leave_type_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Leave]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "employee_id": employee_id,
                "finish_on": finish_on,
                "start_on": start_on,
                "half_day": half_day,
                "leave_type_id": leave_type_id,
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

    def delete_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Leave]:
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
        HttpResponse[Leave]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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


class AsyncRawTimeLeavesV1Client:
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
    ) -> AsyncHttpResponse[typing.List[Leave]]:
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
        AsyncHttpResponse[typing.List[Leave]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/leaves",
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
                    typing.List[Leave],
                    parse_obj_as(
                        type_=typing.List[Leave],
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
        half_day: typing.Optional[PostV1TimeLeavesRequestHalfDay] = OMIT,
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

        half_day : typing.Optional[PostV1TimeLeavesRequestHalfDay]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Leave]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/time/leaves",
            method="POST",
            json={
                "start_on": start_on,
                "finish_on": finish_on,
                "employee_id": employee_id,
                "leave_type_id": leave_type_id,
                "description": description,
                "half_day": half_day,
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
    ) -> AsyncHttpResponse[Leave]:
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
        AsyncHttpResponse[Leave]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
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

    async def update_a_leave(
        self,
        id: str,
        *,
        description: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        finish_on: typing.Optional[int] = OMIT,
        start_on: typing.Optional[str] = OMIT,
        half_day: typing.Optional[PutV1TimeLeavesIdRequestHalfDay] = OMIT,
        leave_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Leave]:
        """
        Update a Leave

        Parameters
        ----------
        id : str
            (Required)

        description : typing.Optional[str]

        employee_id : typing.Optional[int]

        finish_on : typing.Optional[int]

        start_on : typing.Optional[str]

        half_day : typing.Optional[PutV1TimeLeavesIdRequestHalfDay]

        leave_type_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Leave]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="PUT",
            json={
                "description": description,
                "employee_id": employee_id,
                "finish_on": finish_on,
                "start_on": start_on,
                "half_day": half_day,
                "leave_type_id": leave_type_id,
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

    async def delete_a_leave_by_id(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Leave]:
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
        AsyncHttpResponse[Leave]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/time/leaves/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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
