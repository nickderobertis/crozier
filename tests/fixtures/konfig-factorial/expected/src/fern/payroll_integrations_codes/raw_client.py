

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.code import Code
from ..types.employee_v2 import EmployeeV2
from .types.get_v2payroll_integrations_codes_id_find_employee_request_integration import (
    GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration,
)
from .types.get_v2payroll_integrations_codes_request_integration import GetV2PayrollIntegrationsCodesRequestIntegration
from .types.post_v2payroll_integrations_codes_request_codeable_type import (
    PostV2PayrollIntegrationsCodesRequestCodeableType,
)
from .types.post_v2payroll_integrations_codes_request_integration import (
    PostV2PayrollIntegrationsCodesRequestIntegration,
)
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawPayrollIntegrationsCodesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_codes_for_a_specific_integration(
        self,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration] = None,
        code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[Code]]:
        """
        This endpoint allows fetching all available Codes, scoped to the integration name

        Parameters
        ----------
        integration : typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration]
            Payroll Integration name

        code : typing.Optional[str]
            Unique identifier to relate Factorial with different payroll softwares

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Code]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/payroll_integrations/codes",
            method="GET",
            params={
                "integration": integration,
                "code": code,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Code],
                    parse_obj_as(
                        type_=typing.List[Code],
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

    def create_a_payroll_integration_code(
        self,
        *,
        code: str,
        codeable_id: int,
        codeable_type: PostV2PayrollIntegrationsCodesRequestCodeableType,
        integration: PostV2PayrollIntegrationsCodesRequestIntegration,
        forfait_jours: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Code]:
        """
        This endpoint allows you create and store Payroll Integrations Codes in Factorial.

        Parameters
        ----------
        code : str

        codeable_id : int

        codeable_type : PostV2PayrollIntegrationsCodesRequestCodeableType

        integration : PostV2PayrollIntegrationsCodesRequestIntegration

        forfait_jours : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Code]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/payroll_integrations/codes",
            method="POST",
            json={
                "code": code,
                "codeable_id": codeable_id,
                "codeable_type": codeable_type,
                "integration": integration,
                "forfait_jours": forfait_jours,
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
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    def delete_a_payroll_integration_code(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Code]:
        """
        Deletes an existing payroll code

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Code]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    def update_a_payroll_integration_code(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Code]:
        """
        Update a Payroll Integration Code

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : typing.Optional[int]

        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Code]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "code": code,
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
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    def find_employee_assigned_to_a_payroll_integration_code(
        self,
        id: str,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[typing.List[EmployeeV2]]:
        """
        This endpoint allows fetching an Employee through a Payroll Integration Code

        Parameters
        ----------
        id : str
            (Required)

        integration : typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration]
            Payroll Integration name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[EmployeeV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id)}/find_employee",
            method="GET",
            params={
                "integration": integration,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EmployeeV2],
                    parse_obj_as(
                        type_=typing.List[EmployeeV2],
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


class AsyncRawPayrollIntegrationsCodesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_codes_for_a_specific_integration(
        self,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration] = None,
        code: typing.Optional[str] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[Code]]:
        """
        This endpoint allows fetching all available Codes, scoped to the integration name

        Parameters
        ----------
        integration : typing.Optional[GetV2PayrollIntegrationsCodesRequestIntegration]
            Payroll Integration name

        code : typing.Optional[str]
            Unique identifier to relate Factorial with different payroll softwares

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Code]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/payroll_integrations/codes",
            method="GET",
            params={
                "integration": integration,
                "code": code,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Code],
                    parse_obj_as(
                        type_=typing.List[Code],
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

    async def create_a_payroll_integration_code(
        self,
        *,
        code: str,
        codeable_id: int,
        codeable_type: PostV2PayrollIntegrationsCodesRequestCodeableType,
        integration: PostV2PayrollIntegrationsCodesRequestIntegration,
        forfait_jours: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Code]:
        """
        This endpoint allows you create and store Payroll Integrations Codes in Factorial.

        Parameters
        ----------
        code : str

        codeable_id : int

        codeable_type : PostV2PayrollIntegrationsCodesRequestCodeableType

        integration : PostV2PayrollIntegrationsCodesRequestIntegration

        forfait_jours : typing.Optional[bool]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Code]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/payroll_integrations/codes",
            method="POST",
            json={
                "code": code,
                "codeable_id": codeable_id,
                "codeable_type": codeable_type,
                "integration": integration,
                "forfait_jours": forfait_jours,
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
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    async def delete_a_payroll_integration_code(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Code]:
        """
        Deletes an existing payroll code

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Code]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    async def update_a_payroll_integration_code(
        self,
        id_path_param: str,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Code]:
        """
        Update a Payroll Integration Code

        Parameters
        ----------
        id_path_param : str
            (Required)

        id : typing.Optional[int]

        code : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Code]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id_path_param)}",
            method="PATCH",
            json={
                "id": id,
                "code": code,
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
                    Code,
                    parse_obj_as(
                        type_=Code,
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

    async def find_employee_assigned_to_a_payroll_integration_code(
        self,
        id: str,
        *,
        integration: typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration] = None,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[typing.List[EmployeeV2]]:
        """
        This endpoint allows fetching an Employee through a Payroll Integration Code

        Parameters
        ----------
        id : str
            (Required)

        integration : typing.Optional[GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration]
            Payroll Integration name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[EmployeeV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/payroll_integrations/codes/{encode_path_param(id)}/find_employee",
            method="GET",
            params={
                "integration": integration,
            },
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[EmployeeV2],
                    parse_obj_as(
                        type_=typing.List[EmployeeV2],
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
