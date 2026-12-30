

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.supplement import Supplement
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPayrollSupplementsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_supplements(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Supplement]]:
        """
        Get all supplements

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Supplement]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/supplements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Supplement],
                    parse_obj_as(
                        type_=typing.List[Supplement],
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

    def create_supplements(
        self,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Supplement]:
        """
        Create supplements

        Parameters
        ----------
        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Supplement]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/supplements",
            method="POST",
            json={
                "employee_id": employee_id,
                "amount_in_cents": amount_in_cents,
                "effective_on": effective_on,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "payroll_policy_period_id": payroll_policy_period_id,
                "unit": unit,
                "contracts_compensation_id": contracts_compensation_id,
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
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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

    def update_supplements(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Supplement]:
        """
        Update supplements

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Supplement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/supplements/{encode_path_param(id)}",
            method="PUT",
            json={
                "employee_id": employee_id,
                "amount_in_cents": amount_in_cents,
                "effective_on": effective_on,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "payroll_policy_period_id": payroll_policy_period_id,
                "unit": unit,
                "contracts_compensation_id": contracts_compensation_id,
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
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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

    def delete_supplements(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Supplement]:
        """
        Delete supplements

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Supplement]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/supplements/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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


class AsyncRawPayrollSupplementsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_supplements(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Supplement]]:
        """
        Get all supplements

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Supplement]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/supplements",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Supplement],
                    parse_obj_as(
                        type_=typing.List[Supplement],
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

    async def create_supplements(
        self,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Supplement]:
        """
        Create supplements

        Parameters
        ----------
        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Supplement]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/supplements",
            method="POST",
            json={
                "employee_id": employee_id,
                "amount_in_cents": amount_in_cents,
                "effective_on": effective_on,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "payroll_policy_period_id": payroll_policy_period_id,
                "unit": unit,
                "contracts_compensation_id": contracts_compensation_id,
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
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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

    async def update_supplements(
        self,
        id: str,
        *,
        employee_id: typing.Optional[int] = OMIT,
        amount_in_cents: typing.Optional[int] = OMIT,
        effective_on: typing.Optional[str] = OMIT,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        payroll_policy_period_id: typing.Optional[int] = OMIT,
        unit: typing.Optional[str] = OMIT,
        contracts_compensation_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Supplement]:
        """
        Update supplements

        Parameters
        ----------
        id : str
            (Required)

        employee_id : typing.Optional[int]

        amount_in_cents : typing.Optional[int]

        effective_on : typing.Optional[str]

        contracts_taxonomy_id : typing.Optional[int]

        payroll_policy_period_id : typing.Optional[int]

        unit : typing.Optional[str]

        contracts_compensation_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Supplement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/supplements/{encode_path_param(id)}",
            method="PUT",
            json={
                "employee_id": employee_id,
                "amount_in_cents": amount_in_cents,
                "effective_on": effective_on,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "payroll_policy_period_id": payroll_policy_period_id,
                "unit": unit,
                "contracts_compensation_id": contracts_compensation_id,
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
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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

    async def delete_supplements(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Supplement]:
        """
        Delete supplements

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Supplement]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/supplements/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Supplement,
                    parse_obj_as(
                        type_=Supplement,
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
