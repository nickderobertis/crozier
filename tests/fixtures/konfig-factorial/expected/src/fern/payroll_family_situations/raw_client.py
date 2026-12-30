

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.family_situation import FamilySituation
from .types.post_v1payroll_family_situation_request_civil_status import PostV1PayrollFamilySituationRequestCivilStatus
from .types.put_v1payroll_family_situation_id_request_civil_status import (
    PutV1PayrollFamilySituationIdRequestCivilStatus,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPayrollFamilySituationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_family_situations_only_fr_employees(
        self, *, employee_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[FamilySituation]]:
        """
        Get all family situations - only FR employees

        Parameters
        ----------
        employee_id : typing.Optional[str]
            Get all family situations given an employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[FamilySituation]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/family_situation",
            method="GET",
            params={
                "employee_id": employee_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FamilySituation],
                    parse_obj_as(
                        type_=typing.List[FamilySituation],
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

    def create_a_family_situation(
        self,
        *,
        employee_id: int,
        civil_status: PostV1PayrollFamilySituationRequestCivilStatus,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FamilySituation]:
        """
        Create a Family Situation

        Parameters
        ----------
        employee_id : int

        civil_status : PostV1PayrollFamilySituationRequestCivilStatus

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FamilySituation]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/family_situation",
            method="POST",
            json={
                "employee_id": employee_id,
                "civil_status": civil_status,
                "number_of_dependants": number_of_dependants,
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
                    FamilySituation,
                    parse_obj_as(
                        type_=FamilySituation,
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

    def update_a_family_situation(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        civil_status: typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus] = OMIT,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[FamilySituation]:
        """
        Update a Family Situation

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        civil_status : typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus]

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[FamilySituation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/family_situation/{encode_path_param(id)}",
            method="PUT",
            json={
                "employee_id": employee_id,
                "civil_status": civil_status,
                "number_of_dependants": number_of_dependants,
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
                    FamilySituation,
                    parse_obj_as(
                        type_=FamilySituation,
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


class AsyncRawPayrollFamilySituationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_family_situations_only_fr_employees(
        self, *, employee_id: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[FamilySituation]]:
        """
        Get all family situations - only FR employees

        Parameters
        ----------
        employee_id : typing.Optional[str]
            Get all family situations given an employee

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[FamilySituation]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/family_situation",
            method="GET",
            params={
                "employee_id": employee_id,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[FamilySituation],
                    parse_obj_as(
                        type_=typing.List[FamilySituation],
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

    async def create_a_family_situation(
        self,
        *,
        employee_id: int,
        civil_status: PostV1PayrollFamilySituationRequestCivilStatus,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FamilySituation]:
        """
        Create a Family Situation

        Parameters
        ----------
        employee_id : int

        civil_status : PostV1PayrollFamilySituationRequestCivilStatus

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FamilySituation]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/family_situation",
            method="POST",
            json={
                "employee_id": employee_id,
                "civil_status": civil_status,
                "number_of_dependants": number_of_dependants,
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
                    FamilySituation,
                    parse_obj_as(
                        type_=FamilySituation,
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

    async def update_a_family_situation(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        civil_status: typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus] = OMIT,
        number_of_dependants: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[FamilySituation]:
        """
        Update a Family Situation

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        civil_status : typing.Optional[PutV1PayrollFamilySituationIdRequestCivilStatus]

        number_of_dependants : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[FamilySituation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/family_situation/{encode_path_param(id)}",
            method="PUT",
            json={
                "employee_id": employee_id,
                "civil_status": civil_status,
                "number_of_dependants": number_of_dependants,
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
                    FamilySituation,
                    parse_obj_as(
                        type_=FamilySituation,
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
