

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.workplace import Workplace
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreWorkplacesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_workplaces(
        self,
        *,
        ids: typing.Optional[str] = None,
        employee_ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Workplace]]:
        """
        This endpoint allows you to retrieve all workplaces for a company

        Parameters
        ----------
        ids : typing.Optional[str]
            Workplaces id comma separated values

        employee_ids : typing.Optional[str]
            Employees id comma separated values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Workplace]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/workplaces",
            method="GET",
            params={
                "ids": ids,
                "employee_ids": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Workplace],
                    parse_obj_as(
                        type_=typing.List[Workplace],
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

    def create_a_workplace(
        self,
        *,
        name: str,
        country: str,
        timezone: str,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workplace]:
        """
        Creates a workplace for a company

        Parameters
        ----------
        name : str

        country : str

        timezone : str

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        company_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        main : typing.Optional[bool]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workplace]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/workplaces",
            method="POST",
            json={
                "name": name,
                "country": country,
                "state": state,
                "city": city,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "postal_code": postal_code,
                "phone_number": phone_number,
                "company_id": company_id,
                "legal_entity_id": legal_entity_id,
                "main": main,
                "latitude": latitude,
                "longitude": longitude,
                "timezone": timezone,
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
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    def get_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Workplace]:
        """
        This endpoint allows you to retrieve a workplace by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workplace]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    def updates_a_workplace(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Workplace]:
        """
        Updates a workplace of a company

        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        country : typing.Optional[str]

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        payroll_policy_id : typing.Optional[int]

        main : typing.Optional[bool]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Workplace]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "country": country,
                "state": state,
                "city": city,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "postal_code": postal_code,
                "phone_number": phone_number,
                "payroll_policy_id": payroll_policy_id,
                "main": main,
                "timezone": timezone,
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
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    def delete_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Workplace]]:
        """
        Delete a workplace

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Workplace]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Workplace],
                    parse_obj_as(
                        type_=typing.List[Workplace],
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


class AsyncRawCoreWorkplacesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_workplaces(
        self,
        *,
        ids: typing.Optional[str] = None,
        employee_ids: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Workplace]]:
        """
        This endpoint allows you to retrieve all workplaces for a company

        Parameters
        ----------
        ids : typing.Optional[str]
            Workplaces id comma separated values

        employee_ids : typing.Optional[str]
            Employees id comma separated values

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Workplace]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/workplaces",
            method="GET",
            params={
                "ids": ids,
                "employee_ids": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Workplace],
                    parse_obj_as(
                        type_=typing.List[Workplace],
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

    async def create_a_workplace(
        self,
        *,
        name: str,
        country: str,
        timezone: str,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        latitude: typing.Optional[float] = OMIT,
        longitude: typing.Optional[float] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workplace]:
        """
        Creates a workplace for a company

        Parameters
        ----------
        name : str

        country : str

        timezone : str

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        company_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        main : typing.Optional[bool]

        latitude : typing.Optional[float]

        longitude : typing.Optional[float]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workplace]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/workplaces",
            method="POST",
            json={
                "name": name,
                "country": country,
                "state": state,
                "city": city,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "postal_code": postal_code,
                "phone_number": phone_number,
                "company_id": company_id,
                "legal_entity_id": legal_entity_id,
                "main": main,
                "latitude": latitude,
                "longitude": longitude,
                "timezone": timezone,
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
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    async def get_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Workplace]:
        """
        This endpoint allows you to retrieve a workplace by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workplace]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    async def updates_a_workplace(
        self,
        id: int,
        *,
        name: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        main: typing.Optional[bool] = OMIT,
        timezone: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Workplace]:
        """
        Updates a workplace of a company

        Parameters
        ----------
        id : int

        name : typing.Optional[str]

        country : typing.Optional[str]

        state : typing.Optional[str]

        city : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        postal_code : typing.Optional[str]

        phone_number : typing.Optional[str]

        payroll_policy_id : typing.Optional[int]

        main : typing.Optional[bool]

        timezone : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Workplace]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="PUT",
            json={
                "name": name,
                "country": country,
                "state": state,
                "city": city,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "postal_code": postal_code,
                "phone_number": phone_number,
                "payroll_policy_id": payroll_policy_id,
                "main": main,
                "timezone": timezone,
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
                    Workplace,
                    parse_obj_as(
                        type_=Workplace,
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

    async def delete_a_workplace(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Workplace]]:
        """
        Delete a workplace

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Workplace]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/workplaces/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Workplace],
                    parse_obj_as(
                        type_=typing.List[Workplace],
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
