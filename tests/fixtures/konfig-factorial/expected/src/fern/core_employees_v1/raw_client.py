

import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..types.employee import Employee
from .types.post_v1employees_request_role import PostV1EmployeesRequestRole
from .types.put_v1employees_id_request_role import PutV1EmployeesIdRequestRole
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawCoreEmployeesV1Client:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_employees_from_a_company(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Employee]]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Employee]]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/employees",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Employee],
                    parse_obj_as(
                        type_=typing.List[Employee],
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
        start_date: typing.Optional[str] = OMIT,
        regular_access_starts_on: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PostV1EmployeesRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Employee]:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        start_date : typing.Optional[str]

        regular_access_starts_on : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PostV1EmployeesRequestRole]

        timeoff_manager_id : typing.Optional[int]

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            Created
        """
        _response = self._client_wrapper.httpx_client.request(
            "v1/employees",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "start_date": start_date,
                "regular_access_starts_on": regular_access_starts_on,
                "manager_id": manager_id,
                "role": role,
                "timeoff_manager_id": timeoff_manager_id,
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
                "company_identifier": company_identifier,
                "phone_number": phone_number,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
    ) -> HttpResponse[Employee]:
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
        HttpResponse[Employee]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PutV1EmployeesIdRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Employee]:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PutV1EmployeesIdRequestRole]

        timeoff_manager_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}",
            method="PUT",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "manager_id": manager_id,
                "role": role,
                "timeoff_manager_id": timeoff_manager_id,
                "company_identifier": company_identifier,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[Employee]:
        """
        Terminate employee

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}/terminate",
            method="POST",
            json={
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
    ) -> HttpResponse[Employee]:
        """
        Unterminate employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            OK
        """
        _response = self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}/unterminate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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


class AsyncRawCoreEmployeesV1Client:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_employees_from_a_company(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Employee]]:
        """
        Only `admins` can see all the employees' information, `regular users` will get a restricted version of the payload as a response based on the permission set by the admin

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Employee]]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/employees",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Employee],
                    parse_obj_as(
                        type_=typing.List[Employee],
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
        start_date: typing.Optional[str] = OMIT,
        regular_access_starts_on: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PostV1EmployeesRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        phone_number: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Employee]:
        """
        Create employee

        Parameters
        ----------
        email : str

        first_name : str

        last_name : str

        birthday_on : typing.Optional[str]

        start_date : typing.Optional[str]

        regular_access_starts_on : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PostV1EmployeesRequestRole]

        timeoff_manager_id : typing.Optional[int]

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        company_identifier : typing.Optional[str]

        phone_number : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            Created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "v1/employees",
            method="POST",
            json={
                "email": email,
                "first_name": first_name,
                "last_name": last_name,
                "birthday_on": birthday_on,
                "start_date": start_date,
                "regular_access_starts_on": regular_access_starts_on,
                "manager_id": manager_id,
                "role": role,
                "timeoff_manager_id": timeoff_manager_id,
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
                "company_identifier": company_identifier,
                "phone_number": phone_number,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
    ) -> AsyncHttpResponse[Employee]:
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
        AsyncHttpResponse[Employee]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
        first_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        manager_id: typing.Optional[int] = OMIT,
        role: typing.Optional[PutV1EmployeesIdRequestRole] = OMIT,
        timeoff_manager_id: typing.Optional[int] = OMIT,
        company_identifier: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Employee]:
        """
        Update employee

        Parameters
        ----------
        id : str
            (Required)

        first_name : typing.Optional[str]

        last_name : typing.Optional[str]

        manager_id : typing.Optional[int]

        role : typing.Optional[PutV1EmployeesIdRequestRole]

        timeoff_manager_id : typing.Optional[int]

        company_identifier : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}",
            method="PUT",
            json={
                "first_name": first_name,
                "last_name": last_name,
                "manager_id": manager_id,
                "role": role,
                "timeoff_manager_id": timeoff_manager_id,
                "company_identifier": company_identifier,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
        terminated_on: typing.Optional[str] = OMIT,
        termination_reason: typing.Optional[str] = OMIT,
        termination_assigned_manager_id: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[Employee]:
        """
        Terminate employee

        Parameters
        ----------
        id : str
            (Required)

        terminated_on : typing.Optional[str]

        termination_reason : typing.Optional[str]

        termination_assigned_manager_id : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}/terminate",
            method="POST",
            json={
                "terminated_on": terminated_on,
                "termination_reason": termination_reason,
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
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
    ) -> AsyncHttpResponse[Employee]:
        """
        Unterminate employee

        Parameters
        ----------
        id : str
            (Required)

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            OK
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"v1/employees/{encode_path_param(id)}/unterminate",
            method="POST",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    Employee,
                    parse_obj_as(
                        type_=Employee,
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
