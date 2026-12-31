

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.contract_version import ContractVersion
from .types.post_v1payroll_contract_versions_request_salary_frequency import (
    PostV1PayrollContractVersionsRequestSalaryFrequency,
)
from .types.post_v1payroll_contract_versions_request_working_hours_frequency import (
    PostV1PayrollContractVersionsRequestWorkingHoursFrequency,
)
from .types.put_v1payroll_contract_versions_id_request_salary_frequency import (
    PutV1PayrollContractVersionsIdRequestSalaryFrequency,
)
from .types.put_v1payroll_contract_versions_id_request_working_hours_frequency import (
    PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPayrollContractsClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[ContractVersion]]:
        """
        Get all contract Versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ContractVersion]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/contract_versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ContractVersion],
                    parse_obj_as(
                        type_=typing.List[ContractVersion],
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

    def create_contract_versions(
        self,
        *,
        effective_on: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContractVersion]:
        """
        Create contract Versions

        Parameters
        ----------
        effective_on : typing.Optional[str]

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContractVersion]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/contract_versions",
            method="POST",
            json={
                "effective_on": effective_on,
                "employee_id": employee_id,
                "starts_on": starts_on,
                "ends_on": ends_on,
                "working_hours_frequency": working_hours_frequency,
                "working_week_days": working_week_days,
                "working_hours": working_hours,
                "salary_frequency": salary_frequency,
                "salary_amount": salary_amount,
                "job_title": job_title,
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
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    def update_contract_version(
        self,
        id: str,
        *,
        effective_on: str,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        es_cotization_group: typing.Optional[int] = OMIT,
        es_professional_category_id: typing.Optional[int] = OMIT,
        es_education_level_id: typing.Optional[int] = OMIT,
        es_contract_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[ContractVersion]:
        """
        Update contract Version

        Parameters
        ----------
        id : str
            (Required)

        effective_on : str

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        es_cotization_group : typing.Optional[int]
            the cotization group id for Spain contracts

        es_professional_category_id : typing.Optional[int]
            the professional category id for Spain contracts

        es_education_level_id : typing.Optional[int]
            the education level id for Spain contracts

        es_contract_type_id : typing.Optional[int]
            the contract type id for Spain contracts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContractVersion]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/contract_versions/{encode_path_param(id)}",
            method="PUT",
            json={
                "effective_on": effective_on,
                "employee_id": employee_id,
                "starts_on": starts_on,
                "ends_on": ends_on,
                "working_hours_frequency": working_hours_frequency,
                "working_week_days": working_week_days,
                "working_hours": working_hours,
                "salary_frequency": salary_frequency,
                "salary_amount": salary_amount,
                "job_title": job_title,
                "es_cotization_group": es_cotization_group,
                "es_professional_category_id": es_professional_category_id,
                "es_education_level_id": es_education_level_id,
                "es_contract_type_id": es_contract_type_id,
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
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    def delete_contract_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[ContractVersion]:
        """
        Delete contract Version

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[ContractVersion]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/payroll/contract_versions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    def get_all_reference_contracts(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[ContractVersion]]:
        """
        The reference contract is the contract that applies today. If no contract applies today, we will return the nearest upcoming contract. If there are no upcoming contracts, we will provide the most recent past contract.

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[ContractVersion]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/payroll/reference_contracts",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ContractVersion],
                    parse_obj_as(
                        type_=typing.List[ContractVersion],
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


class AsyncRawPayrollContractsClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_contract_versions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[ContractVersion]]:
        """
        Get all contract Versions

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ContractVersion]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/contract_versions",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ContractVersion],
                    parse_obj_as(
                        type_=typing.List[ContractVersion],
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

    async def create_contract_versions(
        self,
        *,
        effective_on: typing.Optional[str] = OMIT,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContractVersion]:
        """
        Create contract Versions

        Parameters
        ----------
        effective_on : typing.Optional[str]

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PostV1PayrollContractVersionsRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PostV1PayrollContractVersionsRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContractVersion]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/contract_versions",
            method="POST",
            json={
                "effective_on": effective_on,
                "employee_id": employee_id,
                "starts_on": starts_on,
                "ends_on": ends_on,
                "working_hours_frequency": working_hours_frequency,
                "working_week_days": working_week_days,
                "working_hours": working_hours,
                "salary_frequency": salary_frequency,
                "salary_amount": salary_amount,
                "job_title": job_title,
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
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    async def update_contract_version(
        self,
        id: str,
        *,
        effective_on: str,
        employee_id: typing.Optional[int] = OMIT,
        starts_on: typing.Optional[str] = OMIT,
        ends_on: typing.Optional[str] = OMIT,
        working_hours_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency] = OMIT,
        working_week_days: typing.Optional[str] = OMIT,
        working_hours: typing.Optional[int] = OMIT,
        salary_frequency: typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency] = OMIT,
        salary_amount: typing.Optional[int] = OMIT,
        job_title: typing.Optional[str] = OMIT,
        es_cotization_group: typing.Optional[int] = OMIT,
        es_professional_category_id: typing.Optional[int] = OMIT,
        es_education_level_id: typing.Optional[int] = OMIT,
        es_contract_type_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[ContractVersion]:
        """
        Update contract Version

        Parameters
        ----------
        id : str
            (Required)

        effective_on : str

        employee_id : typing.Optional[int]

        starts_on : typing.Optional[str]

        ends_on : typing.Optional[str]

        working_hours_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestWorkingHoursFrequency]

        working_week_days : typing.Optional[str]

        working_hours : typing.Optional[int]

        salary_frequency : typing.Optional[PutV1PayrollContractVersionsIdRequestSalaryFrequency]

        salary_amount : typing.Optional[int]

        job_title : typing.Optional[str]

        es_cotization_group : typing.Optional[int]
            the cotization group id for Spain contracts

        es_professional_category_id : typing.Optional[int]
            the professional category id for Spain contracts

        es_education_level_id : typing.Optional[int]
            the education level id for Spain contracts

        es_contract_type_id : typing.Optional[int]
            the contract type id for Spain contracts

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContractVersion]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/contract_versions/{encode_path_param(id)}",
            method="PUT",
            json={
                "effective_on": effective_on,
                "employee_id": employee_id,
                "starts_on": starts_on,
                "ends_on": ends_on,
                "working_hours_frequency": working_hours_frequency,
                "working_week_days": working_week_days,
                "working_hours": working_hours,
                "salary_frequency": salary_frequency,
                "salary_amount": salary_amount,
                "job_title": job_title,
                "es_cotization_group": es_cotization_group,
                "es_professional_category_id": es_professional_category_id,
                "es_education_level_id": es_education_level_id,
                "es_contract_type_id": es_contract_type_id,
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
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    async def delete_contract_version(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[ContractVersion]:
        """
        Delete contract Version

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[ContractVersion]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/payroll/contract_versions/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    ContractVersion,
                    parse_obj_as(
                        type_=ContractVersion,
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

    async def get_all_reference_contracts(
        self,
        *,
        employee_ids: typing.Optional[typing.Union[int, typing.Sequence[int]]] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[ContractVersion]]:
        """
        The reference contract is the contract that applies today. If no contract applies today, we will return the nearest upcoming contract. If there are no upcoming contracts, we will provide the most recent past contract.

        Parameters
        ----------
        employee_ids : typing.Optional[typing.Union[int, typing.Sequence[int]]]
            Employees id array

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[ContractVersion]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/payroll/reference_contracts",
            method="GET",
            params={
                "employee_ids[]": employee_ids,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[ContractVersion],
                    parse_obj_as(
                        type_=typing.List[ContractVersion],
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
