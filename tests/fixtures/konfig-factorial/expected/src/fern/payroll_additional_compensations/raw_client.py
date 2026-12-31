

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.compensation import Compensation
from .types.post_v1payroll_compensations_request_calculation import PostV1PayrollCompensationsRequestCalculation
from .types.post_v1payroll_compensations_request_compensation_type import (
    PostV1PayrollCompensationsRequestCompensationType,
)
from .types.post_v1payroll_compensations_request_recurrence import PostV1PayrollCompensationsRequestRecurrence
from .types.post_v1payroll_compensations_request_unit import PostV1PayrollCompensationsRequestUnit
from .types.put_v1payroll_compensations_id_request_calculation import PutV1PayrollCompensationsIdRequestCalculation
from .types.put_v1payroll_compensations_id_request_compensation_type import (
    PutV1PayrollCompensationsIdRequestCompensationType,
)
from .types.put_v1payroll_compensations_id_request_recurrence import PutV1PayrollCompensationsIdRequestRecurrence
from .types.put_v1payroll_compensations_id_request_unit import PutV1PayrollCompensationsIdRequestUnit
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPayrollAdditionalCompensationsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_compensations(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        contract_version_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Compensation]]:
        """
        This endpoint allows you to retrieve compensations for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Compensations id array

        contract_version_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Contract versions id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Compensation]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/compensations",
            method="GET",
            params={
                "ids": ids,
                "contract_version_ids": contract_version_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Compensation],
                    parse_obj_as(
                        type_=typing.List[Compensation],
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

    def create_a_compensation(
        self,
        *,
        contract_version_id: int,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PostV1PayrollCompensationsRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PostV1PayrollCompensationsRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PostV1PayrollCompensationsRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PostV1PayrollCompensationsRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Compensation]:
        """
        Creates a compensation for a contract.

        Parameters
        ----------
        contract_version_id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PostV1PayrollCompensationsRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PostV1PayrollCompensationsRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PostV1PayrollCompensationsRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PostV1PayrollCompensationsRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Compensation]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/compensations",
            method="POST",
            json={
                "contract_version_id": contract_version_id,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "description": description,
                "compensation_type": compensation_type,
                "amount": amount,
                "unit": unit,
                "sync_with_supplements": sync_with_supplements,
                "payroll_policy_id": payroll_policy_id,
                "recurrence_count": recurrence_count,
                "starts_on": starts_on,
                "recurrence": recurrence,
                "first_payment_on": first_payment_on,
                "calculation": calculation,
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
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    def get_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Compensation]:
        """
        This endpoint allows you to retrieve a compensation by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Compensation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    def updates_a_compensation(
        self,
        id: int,
        *,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PutV1PayrollCompensationsIdRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PutV1PayrollCompensationsIdRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Compensation]:
        """
        Updates a compensation for a contract.

        Parameters
        ----------
        id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PutV1PayrollCompensationsIdRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PutV1PayrollCompensationsIdRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Compensation]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="PUT",
            json={
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "description": description,
                "compensation_type": compensation_type,
                "amount": amount,
                "unit": unit,
                "sync_with_supplements": sync_with_supplements,
                "payroll_policy_id": payroll_policy_id,
                "recurrence_count": recurrence_count,
                "starts_on": starts_on,
                "recurrence": recurrence,
                "first_payment_on": first_payment_on,
                "calculation": calculation,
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
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    def delete_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Compensation]]:
        """
        Delete a compensation

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Compensation]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Compensation],
                    parse_obj_as(
                        type_=typing.List[Compensation],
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


class AsyncRawPayrollAdditionalCompensationsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_compensations(
        self,
        *,
        ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        contract_version_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Compensation]]:
        """
        This endpoint allows you to retrieve compensations for a company

        Parameters
        ----------
        ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Compensations id array

        contract_version_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Contract versions id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Compensation]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/compensations",
            method="GET",
            params={
                "ids": ids,
                "contract_version_ids": contract_version_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Compensation],
                    parse_obj_as(
                        type_=typing.List[Compensation],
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

    async def create_a_compensation(
        self,
        *,
        contract_version_id: int,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PostV1PayrollCompensationsRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PostV1PayrollCompensationsRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PostV1PayrollCompensationsRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PostV1PayrollCompensationsRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Compensation]:
        """
        Creates a compensation for a contract.

        Parameters
        ----------
        contract_version_id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PostV1PayrollCompensationsRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PostV1PayrollCompensationsRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PostV1PayrollCompensationsRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PostV1PayrollCompensationsRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Compensation]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/compensations",
            method="POST",
            json={
                "contract_version_id": contract_version_id,
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "description": description,
                "compensation_type": compensation_type,
                "amount": amount,
                "unit": unit,
                "sync_with_supplements": sync_with_supplements,
                "payroll_policy_id": payroll_policy_id,
                "recurrence_count": recurrence_count,
                "starts_on": starts_on,
                "recurrence": recurrence,
                "first_payment_on": first_payment_on,
                "calculation": calculation,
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
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    async def get_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Compensation]:
        """
        This endpoint allows you to retrieve a compensation by id

        Parameters
        ----------
        id : int

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Compensation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    async def updates_a_compensation(
        self,
        id: int,
        *,
        contracts_taxonomy_id: typing.Optional[int] = OMIT,
        description: typing.Optional[str] = OMIT,
        compensation_type: typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType] = OMIT,
        amount: typing.Optional[int] = OMIT,
        unit: typing.Optional[PutV1PayrollCompensationsIdRequestUnit] = OMIT,
        sync_with_supplements: typing.Optional[bool] = OMIT,
        payroll_policy_id: typing.Optional[int] = OMIT,
        recurrence_count: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        recurrence: typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence] = OMIT,
        first_payment_on: typing.Optional[str] = OMIT,
        calculation: typing.Optional[PutV1PayrollCompensationsIdRequestCalculation] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Compensation]:
        """
        Updates a compensation for a contract.

        Parameters
        ----------
        id : int

        contracts_taxonomy_id : typing.Optional[int]

        description : typing.Optional[str]

        compensation_type : typing.Optional[PutV1PayrollCompensationsIdRequestCompensationType]

        amount : typing.Optional[int]

        unit : typing.Optional[PutV1PayrollCompensationsIdRequestUnit]

        sync_with_supplements : typing.Optional[bool]

        payroll_policy_id : typing.Optional[int]

        recurrence_count : typing.Optional[int]

        starts_on : typing.Optional[str]

        recurrence : typing.Optional[PutV1PayrollCompensationsIdRequestRecurrence]

        first_payment_on : typing.Optional[str]

        calculation : typing.Optional[PutV1PayrollCompensationsIdRequestCalculation]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Compensation]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="PUT",
            json={
                "contracts_taxonomy_id": contracts_taxonomy_id,
                "description": description,
                "compensation_type": compensation_type,
                "amount": amount,
                "unit": unit,
                "sync_with_supplements": sync_with_supplements,
                "payroll_policy_id": payroll_policy_id,
                "recurrence_count": recurrence_count,
                "starts_on": starts_on,
                "recurrence": recurrence,
                "first_payment_on": first_payment_on,
                "calculation": calculation,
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
                    Compensation,
                    parse_obj_as(
                        type_=Compensation,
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

    async def delete_a_compensation(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Compensation]]:
        """
        Delete a compensation

        Parameters
        ----------
        id : int
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Compensation]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/compensations/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Compensation],
                    parse_obj_as(
                        type_=typing.List[Compensation],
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
