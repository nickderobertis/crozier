

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.employee_v2 import EmployeeV2
from .types.post_v2core_employees_id_terminate_request_termination_reason_type import (
    PostV2CoreEmployeesIdTerminateRequestTerminationReasonType,
)
from .types.post_v2core_employees_request_gender import PostV2CoreEmployeesRequestGender
from .types.post_v2core_employees_request_identifier_type import PostV2CoreEmployeesRequestIdentifierType
from .types.post_v2core_employees_request_role import PostV2CoreEmployeesRequestRole
from .types.put_v2core_employees_id_request_gender import PutV2CoreEmployeesIdRequestGender
from .types.put_v2core_employees_id_request_identifier_type import PutV2CoreEmployeesIdRequestIdentifierType
from .types.put_v2core_employees_id_request_role import PutV2CoreEmployeesIdRequestRole
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreEmployeesV2Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_employees_from_a_company(
        self, *, full_text_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[EmployeeV2]]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        full_text_name : typing.Optional[str]
            Retrieves the list of employees by full names

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[EmployeeV2]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/employees",
            method="GET",
            params={
                "full_text_name": full_text_name,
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

    def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PostV2CoreEmployeesRequestRole] = OMIT,
        gender: typing.Optional[PostV2CoreEmployeesRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PostV2CoreEmployeesRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmployeeV2]:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        role : typing.Optional[PostV2CoreEmployeesRequestRole]

        gender : typing.Optional[PostV2CoreEmployeesRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PostV2CoreEmployeesRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        company_id : typing.Optional[int]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v2/core/employees",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "role": role,
                "gender": gender,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "nationality": nationality,
                "bank_number": bank_number,
                "country": country,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "swift_bic": swift_bic,
                "company_id": company_id,
                "manager_id": manager_id,
                "location_id": location_id,
                "timeoff_manager_id": timeoff_manager_id,
                "legal_entity_id": legal_entity_id,
                "company_identifier": company_identifier,
                "phone_number": phone_number,
                "social_security_number": social_security_number,
                "tax_id": tax_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def get_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EmployeeV2]:
        """
        Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def update_employee(
        self,
        id: str,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PutV2CoreEmployeesIdRequestRole] = OMIT,
        gender: typing.Optional[PutV2CoreEmployeesIdRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        contact_name: typing.Optional[str] = OMIT,
        contact_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmployeeV2]:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        email : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        birthday_on : typing.Optional[str]

        role : typing.Optional[PutV2CoreEmployeesIdRequestRole]

        gender : typing.Optional[PutV2CoreEmployeesIdRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        contact_name : typing.Optional[str]

        contact_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}",
            method="PUT",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "role": role,
                "gender": gender,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "nationality": nationality,
                "bank_number": bank_number,
                "country": country,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "swift_bic": swift_bic,
                "manager_id": manager_id,
                "location_id": location_id,
                "timeoff_manager_id": timeoff_manager_id,
                "phone_number": phone_number,
                "social_security_number": social_security_number,
                "legal_entity_id": legal_entity_id,
                "company_identifier": company_identifier,
                "contact_name": contact_name,
                "contact_number": contact_number,
                "tax_id": tax_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def invite_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EmployeeV2]:
        """
        When inviting an employee an email is sent to their email. You can resend the email as long as the employee has not accepted the invitation yet.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/invite",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def change_employee_email(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EmployeeV2]:
        """
        Changes the email only if the employee has not been confirmed and it does not exist another employee with the requested email.

        Parameters
        ----------
        id : str
            (Required)

        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/email",
            method="PUT",
            json={
                "email": email,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: str,
        termination_reason: typing.Optional[str] = OMIT,
        termination_reason_type: typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[EmployeeV2]:
        """
        Set the termination date and other termination related parameters for an employee. The employee will finally terminate on the date provided.

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : str

        termination_reason : typing.Optional[str]

        termination_reason_type : typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/terminate",
            method="POST",
            json={
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
                "termination_reason_type": termination_reason_type,
                "termination_assigned_manager_id": termination_assigned_manager_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    def unterminate_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[EmployeeV2]:
        """
        Unterminate the employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[EmployeeV2]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/unterminate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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


class AsyncRawCoreEmployeesV2Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_employees_from_a_company(
        self, *, full_text_name: typing.Optional[str] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[EmployeeV2]]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        full_text_name : typing.Optional[str]
            Retrieves the list of employees by full names

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[EmployeeV2]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/employees",
            method="GET",
            params={
                "full_text_name": full_text_name,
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

    async def create_employee(
        self,
        *,
        email: str,
        first_name: str,
        last_name: str,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PostV2CoreEmployeesRequestRole] = OMIT,
        gender: typing.Optional[PostV2CoreEmployeesRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PostV2CoreEmployeesRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        company_id: typing.Optional[int] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        role : typing.Optional[PostV2CoreEmployeesRequestRole]

        gender : typing.Optional[PostV2CoreEmployeesRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PostV2CoreEmployeesRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        company_id : typing.Optional[int]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v2/core/employees",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "role": role,
                "gender": gender,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "nationality": nationality,
                "bank_number": bank_number,
                "country": country,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "swift_bic": swift_bic,
                "company_id": company_id,
                "manager_id": manager_id,
                "location_id": location_id,
                "timeoff_manager_id": timeoff_manager_id,
                "legal_entity_id": legal_entity_id,
                "company_identifier": company_identifier,
                "phone_number": phone_number,
                "social_security_number": social_security_number,
                "tax_id": tax_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def get_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Only admins can see all the employees' information, regular users will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def update_employee(
        self,
        id: str,
        *,
        email: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        birthday_on: typing.Optional[str] = OMIT,
        role: typing.Optional[PutV2CoreEmployeesIdRequestRole] = OMIT,
        gender: typing.Optional[PutV2CoreEmployeesIdRequestGender] = OMIT,
        identifier: typing.Optional[str] = OMIT,
        identifier_type: typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        bank_number: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        state: typing.Optional[str] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        address_line1: typing.Optional[str] = OMIT,
        address_line2: typing.Optional[str] = OMIT,
        swift_bic: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        location_id: typing.Optional[int] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        social_security_number: typing.Optional[int] = OMIT,
        legal_entity_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        contact_name: typing.Optional[str] = OMIT,
        contact_number: typing.Optional[str] = OMIT,
        tax_id: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        email : typing.Optional[str]

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        birthday_on : typing.Optional[str]

        role : typing.Optional[PutV2CoreEmployeesIdRequestRole]

        gender : typing.Optional[PutV2CoreEmployeesIdRequestGender]

        identifier : typing.Optional[str]

        identifier_type : typing.Optional[PutV2CoreEmployeesIdRequestIdentifierType]

        nationality : typing.Optional[str]

        bank_number : typing.Optional[str]

        country : typing.Optional[str]

        city : typing.Optional[str]

        state : typing.Optional[str]

        postal_code : typing.Optional[str]

        address_line1 : typing.Optional[str]

        address_line2 : typing.Optional[str]

        swift_bic : typing.Optional[str]

        manager_id : typing.Optional[int]

        location_id : typing.Optional[int]

        timeoff_manager_id : typing.Optional[int]

        phone_number : typing.Optional[str]

        social_security_number : typing.Optional[int]

        legal_entity_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        contact_name : typing.Optional[str]

        contact_number : typing.Optional[str]

        tax_id : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}",
            method="PUT",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "role": role,
                "gender": gender,
                "identifier": identifier,
                "identifier_type": identifier_type,
                "nationality": nationality,
                "bank_number": bank_number,
                "country": country,
                "city": city,
                "state": state,
                "postal_code": postal_code,
                "address_line_1": address_line1,
                "address_line_2": address_line2,
                "swift_bic": swift_bic,
                "manager_id": manager_id,
                "location_id": location_id,
                "timeoff_manager_id": timeoff_manager_id,
                "phone_number": phone_number,
                "social_security_number": social_security_number,
                "legal_entity_id": legal_entity_id,
                "company_identifier": company_identifier,
                "contact_name": contact_name,
                "contact_number": contact_number,
                "tax_id": tax_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def invite_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        When inviting an employee an email is sent to their email. You can resend the email as long as the employee has not accepted the invitation yet.

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/invite",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def change_employee_email(
        self, id: str, *, email: str, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Changes the email only if the employee has not been confirmed and it does not exist another employee with the requested email.

        Parameters
        ----------
        id : str
            (Required)

        email : str

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/email",
            method="PUT",
            json={
                "email": email,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def terminate_employee(
        self,
        id: str,
        *,
        terminated_on: str,
        termination_reason: typing.Optional[str] = OMIT,
        termination_reason_type: typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Set the termination date and other termination related parameters for an employee. The employee will finally terminate on the date provided.

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : str

        termination_reason : typing.Optional[str]

        termination_reason_type : typing.Optional[PostV2CoreEmployeesIdTerminateRequestTerminationReasonType]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/terminate",
            method="POST",
            json={
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
                "termination_reason_type": termination_reason_type,
                "termination_assigned_manager_id": termination_assigned_manager_id,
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
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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

    async def unterminate_employee(
        self, id: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[EmployeeV2]:
        """
        Unterminate the employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[EmployeeV2]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v2/core/employees/{encode_path_param(id)}/unterminate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    EmployeeV2,
                    parse_obj_as(
                        type_=EmployeeV2,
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
