

import datetime as dt
import typing
from json.decoder import JSONDecodeError

from ..core.api_error import ApiError
from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.http_response import AsyncHttpResponse, HttpResponse
from ..core.jsonable_encoder import encode_path_param
from ..core.parse_error import ParsingError
from ..core.pydantic_utilities import parse_obj_as
from ..core.request_options import RequestOptions
from ..core.serialization import convert_and_respect_annotation_metadata
from ..errors.bad_request_error import BadRequestError
from ..errors.forbidden_error import ForbiddenError
from ..errors.not_found_error import NotFoundError
from ..types.attendance import Attendance
from ..types.custom_field import CustomField
from ..types.custom_field_value import CustomFieldValue
from ..types.employee import Employee
from ..types.employee_gender import EmployeeGender
from ..types.employee_status import EmployeeStatus
from .types.custom_field_create_display import CustomFieldCreateDisplay
from .types.custom_field_create_field_options import CustomFieldCreateFieldOptions
from .types.custom_field_create_field_type import CustomFieldCreateFieldType
from .types.put_employees_id_custom_fields_name_request_value import PutEmployeesIdCustomFieldsNameRequestValue
from .types.put_employees_id_custom_fields_name_response import PutEmployeesIdCustomFieldsNameResponse
from pydantic import ValidationError


OMIT = typing.cast(typing.Any, ...)


class RawEmployeesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._client_wrapper = client_wrapper

    def get_all_employees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Employee]]:
        """
        Retrieve list of all employees

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Employee]]
            List of employees
        """
        _response = self._client_wrapper.httpx_client.request(
            "employees",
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
        id: typing.Optional[int] = OMIT,
        employee_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        middle_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        birthday: typing.Optional[dt.date] = OMIT,
        gender: typing.Optional[EmployeeGender] = OMIT,
        marital_status: typing.Optional[str] = OMIT,
        ssn_num: typing.Optional[str] = OMIT,
        nic_num: typing.Optional[str] = OMIT,
        other_id: typing.Optional[str] = OMIT,
        driving_license: typing.Optional[str] = OMIT,
        employment_status: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        pay_grade: typing.Optional[int] = OMIT,
        work_station_id: typing.Optional[str] = OMIT,
        address1: typing.Optional[str] = OMIT,
        address2: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        province: typing.Optional[int] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        work_email: typing.Optional[str] = OMIT,
        private_email: typing.Optional[str] = OMIT,
        joined_date: typing.Optional[dt.date] = OMIT,
        confirmation_date: typing.Optional[dt.date] = OMIT,
        supervisor: typing.Optional[int] = OMIT,
        indirect_supervisors: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        termination_date: typing.Optional[dt.date] = OMIT,
        status: typing.Optional[EmployeeStatus] = OMIT,
        approver1: typing.Optional[int] = OMIT,
        approver2: typing.Optional[int] = OMIT,
        approver3: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        employee_id : typing.Optional[str]

        first_name : typing.Optional[str]

        middle_name : typing.Optional[str]

        last_name : typing.Optional[str]

        nationality : typing.Optional[str]

        birthday : typing.Optional[dt.date]

        gender : typing.Optional[EmployeeGender]

        marital_status : typing.Optional[str]

        ssn_num : typing.Optional[str]

        nic_num : typing.Optional[str]

        other_id : typing.Optional[str]

        driving_license : typing.Optional[str]

        employment_status : typing.Optional[int]

        job_title : typing.Optional[int]

        pay_grade : typing.Optional[int]

        work_station_id : typing.Optional[str]

        address1 : typing.Optional[str]

        address2 : typing.Optional[str]

        city : typing.Optional[str]

        country : typing.Optional[str]

        province : typing.Optional[int]

        postal_code : typing.Optional[str]

        home_phone : typing.Optional[str]

        mobile_phone : typing.Optional[str]

        work_phone : typing.Optional[str]

        work_email : typing.Optional[str]

        private_email : typing.Optional[str]

        joined_date : typing.Optional[dt.date]

        confirmation_date : typing.Optional[dt.date]

        supervisor : typing.Optional[int]

        indirect_supervisors : typing.Optional[str]

        department : typing.Optional[int]

        termination_date : typing.Optional[dt.date]

        status : typing.Optional[EmployeeStatus]

        approver1 : typing.Optional[int]

        approver2 : typing.Optional[int]

        approver3 : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            "employees",
            method="POST",
            json={
                "id": id,
                "employee_id": employee_id,
                "first_name": first_name,
                "middle_name": middle_name,
                "last_name": last_name,
                "nationality": nationality,
                "birthday": birthday,
                "gender": gender,
                "marital_status": marital_status,
                "ssn_num": ssn_num,
                "nic_num": nic_num,
                "other_id": other_id,
                "driving_license": driving_license,
                "employment_status": employment_status,
                "job_title": job_title,
                "pay_grade": pay_grade,
                "work_station_id": work_station_id,
                "address1": address1,
                "address2": address2,
                "city": city,
                "country": country,
                "province": province,
                "postal_code": postal_code,
                "home_phone": home_phone,
                "mobile_phone": mobile_phone,
                "work_phone": work_phone,
                "work_email": work_email,
                "private_email": private_email,
                "joined_date": joined_date,
                "confirmation_date": confirmation_date,
                "supervisor": supervisor,
                "indirect_supervisors": indirect_supervisors,
                "department": department,
                "termination_date": termination_date,
                "status": status,
                "approver1": approver1,
                "approver2": approver2,
                "approver3": approver3,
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

    def get_current_employee(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Employee]:
        """
        Get the employee record for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            Current employee data
        """
        _response = self._client_wrapper.httpx_client.request(
            "employees/me",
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

    def get_employee_by_id(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[Employee]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[Employee]
            Employee data
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}",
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
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        employee_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        middle_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        birthday: typing.Optional[dt.date] = OMIT,
        gender: typing.Optional[EmployeeGender] = OMIT,
        marital_status: typing.Optional[str] = OMIT,
        ssn_num: typing.Optional[str] = OMIT,
        nic_num: typing.Optional[str] = OMIT,
        other_id: typing.Optional[str] = OMIT,
        driving_license: typing.Optional[str] = OMIT,
        employment_status: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        pay_grade: typing.Optional[int] = OMIT,
        work_station_id: typing.Optional[str] = OMIT,
        address1: typing.Optional[str] = OMIT,
        address2: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        province: typing.Optional[int] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        work_email: typing.Optional[str] = OMIT,
        private_email: typing.Optional[str] = OMIT,
        joined_date: typing.Optional[dt.date] = OMIT,
        confirmation_date: typing.Optional[dt.date] = OMIT,
        supervisor: typing.Optional[int] = OMIT,
        indirect_supervisors: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        termination_date: typing.Optional[dt.date] = OMIT,
        status: typing.Optional[EmployeeStatus] = OMIT,
        approver1: typing.Optional[int] = OMIT,
        approver2: typing.Optional[int] = OMIT,
        approver3: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id_ : int
            Resource ID

        id : typing.Optional[int]

        employee_id : typing.Optional[str]

        first_name : typing.Optional[str]

        middle_name : typing.Optional[str]

        last_name : typing.Optional[str]

        nationality : typing.Optional[str]

        birthday : typing.Optional[dt.date]

        gender : typing.Optional[EmployeeGender]

        marital_status : typing.Optional[str]

        ssn_num : typing.Optional[str]

        nic_num : typing.Optional[str]

        other_id : typing.Optional[str]

        driving_license : typing.Optional[str]

        employment_status : typing.Optional[int]

        job_title : typing.Optional[int]

        pay_grade : typing.Optional[int]

        work_station_id : typing.Optional[str]

        address1 : typing.Optional[str]

        address2 : typing.Optional[str]

        city : typing.Optional[str]

        country : typing.Optional[str]

        province : typing.Optional[int]

        postal_code : typing.Optional[str]

        home_phone : typing.Optional[str]

        mobile_phone : typing.Optional[str]

        work_phone : typing.Optional[str]

        work_email : typing.Optional[str]

        private_email : typing.Optional[str]

        joined_date : typing.Optional[dt.date]

        confirmation_date : typing.Optional[dt.date]

        supervisor : typing.Optional[int]

        indirect_supervisors : typing.Optional[str]

        department : typing.Optional[int]

        termination_date : typing.Optional[dt.date]

        status : typing.Optional[EmployeeStatus]

        approver1 : typing.Optional[int]

        approver2 : typing.Optional[int]

        approver3 : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "employee_id": employee_id,
                "first_name": first_name,
                "middle_name": middle_name,
                "last_name": last_name,
                "nationality": nationality,
                "birthday": birthday,
                "gender": gender,
                "marital_status": marital_status,
                "ssn_num": ssn_num,
                "nic_num": nic_num,
                "other_id": other_id,
                "driving_license": driving_license,
                "employment_status": employment_status,
                "job_title": job_title,
                "pay_grade": pay_grade,
                "work_station_id": work_station_id,
                "address1": address1,
                "address2": address2,
                "city": city,
                "country": country,
                "province": province,
                "postal_code": postal_code,
                "home_phone": home_phone,
                "mobile_phone": mobile_phone,
                "work_phone": work_phone,
                "work_email": work_email,
                "private_email": private_email,
                "joined_date": joined_date,
                "confirmation_date": confirmation_date,
                "supervisor": supervisor,
                "indirect_supervisors": indirect_supervisors,
                "department": department,
                "termination_date": termination_date,
                "status": status,
                "approver1": approver1,
                "approver2": approver2,
                "approver3": approver3,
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

    def delete_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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

    def get_employee_skills(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/skills",
            method="GET",
            request_options=request_options,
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

    def get_employee_education_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/educations",
            method="GET",
            request_options=request_options,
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

    def get_employee_certifications(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/certifications",
            method="GET",
            request_options=request_options,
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

    def get_employee_languages(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/languages",
            method="GET",
            request_options=request_options,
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

    def get_employee_status_message(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/status",
            method="GET",
            request_options=request_options,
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

    def set_employee_status_message(
        self, id: int, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/status",
            method="POST",
            json={
                "status": status,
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

    def get_employee_attendance_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[Attendance]]:
        """
        Returns attendance records for a specific employee including work_from_home status

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[Attendance]]
            List of attendance records
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/attendance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Attendance],
                    parse_obj_as(
                        type_=typing.List[Attendance],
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

    def get_employee_attendance_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/attendance/summary",
            method="GET",
            request_options=request_options,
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

    def get_employee_leave_requests(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/leaves",
            method="GET",
            request_options=request_options,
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

    def get_employee_leave_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/leaves/summary",
            method="GET",
            request_options=request_options,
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

    def create_user_account_for_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/create-user",
            method="POST",
            request_options=request_options,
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

    def list_employee_custom_field_definitions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomField]]:
        """
        Returns all employee custom field definitions (type = "Employee"), ordered by display order. Admin only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomField]]
            List of custom field definitions
        """
        _response = self._client_wrapper.httpx_client.request(
            "employees/custom-fields",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomField],
                    parse_obj_as(
                        type_=typing.List[CustomField],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def create_employee_custom_field_definition(
        self,
        *,
        name: str,
        field_type: CustomFieldCreateFieldType,
        field_label: str,
        field_validation: typing.Optional[str] = OMIT,
        field_options: typing.Optional[CustomFieldCreateFieldOptions] = OMIT,
        display: typing.Optional[CustomFieldCreateDisplay] = OMIT,
        display_section: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[CustomField]:
        """
        Creates a new employee custom field. The field name must be unique for the Employee type, at most 20 characters, and not a reserved column name. Admin only.

        Parameters
        ----------
        name : str

        field_type : CustomFieldCreateFieldType

        field_label : str

        field_validation : typing.Optional[str]

        field_options : typing.Optional[CustomFieldCreateFieldOptions]
            Options for select-type fields. Accepts a JSON string or an array of {value, label} objects (arrays are JSON-encoded server-side).

        display : typing.Optional[CustomFieldCreateDisplay]

        display_section : typing.Optional[str]

        display_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[CustomField]
            Custom field created
        """
        _response = self._client_wrapper.httpx_client.request(
            "employees/custom-fields",
            method="POST",
            json={
                "name": name,
                "field_type": field_type,
                "field_label": field_label,
                "field_validation": field_validation,
                "field_options": convert_and_respect_annotation_metadata(
                    object_=field_options, annotation=CustomFieldCreateFieldOptions, direction="write"
                ),
                "display": display,
                "display_section": display_section,
                "display_order": display_order,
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
                    CustomField,
                    parse_obj_as(
                        type_=CustomField,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_employee_custom_field_definition(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes an employee custom field definition by id. This cascades to and removes all stored values of that field across employees. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/custom-fields/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def get_employee_custom_field_values(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[typing.List[CustomFieldValue]]:
        """
        Returns all custom field values set for a specific employee. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[typing.List[CustomFieldValue]]
            List of custom field values for the employee
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldValue],
                    parse_obj_as(
                        type_=typing.List[CustomFieldValue],
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def set_employee_custom_field_value(
        self,
        id: int,
        name: str,
        *,
        value: PutEmployeesIdCustomFieldsNameRequestValue,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> HttpResponse[PutEmployeesIdCustomFieldsNameResponse]:
        """
        Sets or updates the value of a custom field for an employee. The field must already be defined for the Employee type. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        name : str
            The custom field name (as defined in the CustomField definition)

        value : PutEmployeesIdCustomFieldsNameRequestValue
            The value to store. For multi-select fields, pass an array (it is JSON-encoded server-side).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[PutEmployeesIdCustomFieldsNameResponse]
            Value saved
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields/{encode_path_param(name)}",
            method="PUT",
            json={
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=PutEmployeesIdCustomFieldsNameRequestValue, direction="write"
                ),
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
                    PutEmployeesIdCustomFieldsNameResponse,
                    parse_obj_as(
                        type_=PutEmployeesIdCustomFieldsNameResponse,
                        object_=_response.json(),
                    ),
                )
                return HttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    def delete_employee_custom_field_value(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> HttpResponse[None]:
        """
        Deletes the stored value of a custom field for an employee. The field definition itself is left untouched. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        name : str
            The custom field name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        HttpResponse[None]
        """
        _response = self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return HttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)


class AsyncRawEmployeesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._client_wrapper = client_wrapper

    async def get_all_employees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Employee]]:
        """
        Retrieve list of all employees

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Employee]]
            List of employees
        """
        _response = await self._client_wrapper.httpx_client.request(
            "employees",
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
        id: typing.Optional[int] = OMIT,
        employee_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        middle_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        birthday: typing.Optional[dt.date] = OMIT,
        gender: typing.Optional[EmployeeGender] = OMIT,
        marital_status: typing.Optional[str] = OMIT,
        ssn_num: typing.Optional[str] = OMIT,
        nic_num: typing.Optional[str] = OMIT,
        other_id: typing.Optional[str] = OMIT,
        driving_license: typing.Optional[str] = OMIT,
        employment_status: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        pay_grade: typing.Optional[int] = OMIT,
        work_station_id: typing.Optional[str] = OMIT,
        address1: typing.Optional[str] = OMIT,
        address2: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        province: typing.Optional[int] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        work_email: typing.Optional[str] = OMIT,
        private_email: typing.Optional[str] = OMIT,
        joined_date: typing.Optional[dt.date] = OMIT,
        confirmation_date: typing.Optional[dt.date] = OMIT,
        supervisor: typing.Optional[int] = OMIT,
        indirect_supervisors: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        termination_date: typing.Optional[dt.date] = OMIT,
        status: typing.Optional[EmployeeStatus] = OMIT,
        approver1: typing.Optional[int] = OMIT,
        approver2: typing.Optional[int] = OMIT,
        approver3: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        employee_id : typing.Optional[str]

        first_name : typing.Optional[str]

        middle_name : typing.Optional[str]

        last_name : typing.Optional[str]

        nationality : typing.Optional[str]

        birthday : typing.Optional[dt.date]

        gender : typing.Optional[EmployeeGender]

        marital_status : typing.Optional[str]

        ssn_num : typing.Optional[str]

        nic_num : typing.Optional[str]

        other_id : typing.Optional[str]

        driving_license : typing.Optional[str]

        employment_status : typing.Optional[int]

        job_title : typing.Optional[int]

        pay_grade : typing.Optional[int]

        work_station_id : typing.Optional[str]

        address1 : typing.Optional[str]

        address2 : typing.Optional[str]

        city : typing.Optional[str]

        country : typing.Optional[str]

        province : typing.Optional[int]

        postal_code : typing.Optional[str]

        home_phone : typing.Optional[str]

        mobile_phone : typing.Optional[str]

        work_phone : typing.Optional[str]

        work_email : typing.Optional[str]

        private_email : typing.Optional[str]

        joined_date : typing.Optional[dt.date]

        confirmation_date : typing.Optional[dt.date]

        supervisor : typing.Optional[int]

        indirect_supervisors : typing.Optional[str]

        department : typing.Optional[int]

        termination_date : typing.Optional[dt.date]

        status : typing.Optional[EmployeeStatus]

        approver1 : typing.Optional[int]

        approver2 : typing.Optional[int]

        approver3 : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            "employees",
            method="POST",
            json={
                "id": id,
                "employee_id": employee_id,
                "first_name": first_name,
                "middle_name": middle_name,
                "last_name": last_name,
                "nationality": nationality,
                "birthday": birthday,
                "gender": gender,
                "marital_status": marital_status,
                "ssn_num": ssn_num,
                "nic_num": nic_num,
                "other_id": other_id,
                "driving_license": driving_license,
                "employment_status": employment_status,
                "job_title": job_title,
                "pay_grade": pay_grade,
                "work_station_id": work_station_id,
                "address1": address1,
                "address2": address2,
                "city": city,
                "country": country,
                "province": province,
                "postal_code": postal_code,
                "home_phone": home_phone,
                "mobile_phone": mobile_phone,
                "work_phone": work_phone,
                "work_email": work_email,
                "private_email": private_email,
                "joined_date": joined_date,
                "confirmation_date": confirmation_date,
                "supervisor": supervisor,
                "indirect_supervisors": indirect_supervisors,
                "department": department,
                "termination_date": termination_date,
                "status": status,
                "approver1": approver1,
                "approver2": approver2,
                "approver3": approver3,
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

    async def get_current_employee(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Employee]:
        """
        Get the employee record for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            Current employee data
        """
        _response = await self._client_wrapper.httpx_client.request(
            "employees/me",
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

    async def get_employee_by_id(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[Employee]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[Employee]
            Employee data
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}",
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
        id_: int,
        *,
        id: typing.Optional[int] = OMIT,
        employee_id: typing.Optional[str] = OMIT,
        first_name: typing.Optional[str] = OMIT,
        middle_name: typing.Optional[str] = OMIT,
        last_name: typing.Optional[str] = OMIT,
        nationality: typing.Optional[str] = OMIT,
        birthday: typing.Optional[dt.date] = OMIT,
        gender: typing.Optional[EmployeeGender] = OMIT,
        marital_status: typing.Optional[str] = OMIT,
        ssn_num: typing.Optional[str] = OMIT,
        nic_num: typing.Optional[str] = OMIT,
        other_id: typing.Optional[str] = OMIT,
        driving_license: typing.Optional[str] = OMIT,
        employment_status: typing.Optional[int] = OMIT,
        job_title: typing.Optional[int] = OMIT,
        pay_grade: typing.Optional[int] = OMIT,
        work_station_id: typing.Optional[str] = OMIT,
        address1: typing.Optional[str] = OMIT,
        address2: typing.Optional[str] = OMIT,
        city: typing.Optional[str] = OMIT,
        country: typing.Optional[str] = OMIT,
        province: typing.Optional[int] = OMIT,
        postal_code: typing.Optional[str] = OMIT,
        home_phone: typing.Optional[str] = OMIT,
        mobile_phone: typing.Optional[str] = OMIT,
        work_phone: typing.Optional[str] = OMIT,
        work_email: typing.Optional[str] = OMIT,
        private_email: typing.Optional[str] = OMIT,
        joined_date: typing.Optional[dt.date] = OMIT,
        confirmation_date: typing.Optional[dt.date] = OMIT,
        supervisor: typing.Optional[int] = OMIT,
        indirect_supervisors: typing.Optional[str] = OMIT,
        department: typing.Optional[int] = OMIT,
        termination_date: typing.Optional[dt.date] = OMIT,
        status: typing.Optional[EmployeeStatus] = OMIT,
        approver1: typing.Optional[int] = OMIT,
        approver2: typing.Optional[int] = OMIT,
        approver3: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id_ : int
            Resource ID

        id : typing.Optional[int]

        employee_id : typing.Optional[str]

        first_name : typing.Optional[str]

        middle_name : typing.Optional[str]

        last_name : typing.Optional[str]

        nationality : typing.Optional[str]

        birthday : typing.Optional[dt.date]

        gender : typing.Optional[EmployeeGender]

        marital_status : typing.Optional[str]

        ssn_num : typing.Optional[str]

        nic_num : typing.Optional[str]

        other_id : typing.Optional[str]

        driving_license : typing.Optional[str]

        employment_status : typing.Optional[int]

        job_title : typing.Optional[int]

        pay_grade : typing.Optional[int]

        work_station_id : typing.Optional[str]

        address1 : typing.Optional[str]

        address2 : typing.Optional[str]

        city : typing.Optional[str]

        country : typing.Optional[str]

        province : typing.Optional[int]

        postal_code : typing.Optional[str]

        home_phone : typing.Optional[str]

        mobile_phone : typing.Optional[str]

        work_phone : typing.Optional[str]

        work_email : typing.Optional[str]

        private_email : typing.Optional[str]

        joined_date : typing.Optional[dt.date]

        confirmation_date : typing.Optional[dt.date]

        supervisor : typing.Optional[int]

        indirect_supervisors : typing.Optional[str]

        department : typing.Optional[int]

        termination_date : typing.Optional[dt.date]

        status : typing.Optional[EmployeeStatus]

        approver1 : typing.Optional[int]

        approver2 : typing.Optional[int]

        approver3 : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id_)}",
            method="PUT",
            json={
                "id": id,
                "employee_id": employee_id,
                "first_name": first_name,
                "middle_name": middle_name,
                "last_name": last_name,
                "nationality": nationality,
                "birthday": birthday,
                "gender": gender,
                "marital_status": marital_status,
                "ssn_num": ssn_num,
                "nic_num": nic_num,
                "other_id": other_id,
                "driving_license": driving_license,
                "employment_status": employment_status,
                "job_title": job_title,
                "pay_grade": pay_grade,
                "work_station_id": work_station_id,
                "address1": address1,
                "address2": address2,
                "city": city,
                "country": country,
                "province": province,
                "postal_code": postal_code,
                "home_phone": home_phone,
                "mobile_phone": mobile_phone,
                "work_phone": work_phone,
                "work_email": work_email,
                "private_email": private_email,
                "joined_date": joined_date,
                "confirmation_date": confirmation_date,
                "supervisor": supervisor,
                "indirect_supervisors": indirect_supervisors,
                "department": department,
                "termination_date": termination_date,
                "status": status,
                "approver1": approver1,
                "approver2": approver2,
                "approver3": approver3,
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

    async def delete_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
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

    async def get_employee_skills(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/skills",
            method="GET",
            request_options=request_options,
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

    async def get_employee_education_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/educations",
            method="GET",
            request_options=request_options,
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

    async def get_employee_certifications(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/certifications",
            method="GET",
            request_options=request_options,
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

    async def get_employee_languages(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/languages",
            method="GET",
            request_options=request_options,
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

    async def get_employee_status_message(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/status",
            method="GET",
            request_options=request_options,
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

    async def set_employee_status_message(
        self, id: int, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        status : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/status",
            method="POST",
            json={
                "status": status,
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

    async def get_employee_attendance_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[Attendance]]:
        """
        Returns attendance records for a specific employee including work_from_home status

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[Attendance]]
            List of attendance records
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/attendance",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[Attendance],
                    parse_obj_as(
                        type_=typing.List[Attendance],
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

    async def get_employee_attendance_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/attendance/summary",
            method="GET",
            request_options=request_options,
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

    async def get_employee_leave_requests(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/leaves",
            method="GET",
            request_options=request_options,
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

    async def get_employee_leave_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/leaves/summary",
            method="GET",
            request_options=request_options,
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

    async def create_user_account_for_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/create-user",
            method="POST",
            request_options=request_options,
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

    async def list_employee_custom_field_definitions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomField]]:
        """
        Returns all employee custom field definitions (type = "Employee"), ordered by display order. Admin only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomField]]
            List of custom field definitions
        """
        _response = await self._client_wrapper.httpx_client.request(
            "employees/custom-fields",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomField],
                    parse_obj_as(
                        type_=typing.List[CustomField],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def create_employee_custom_field_definition(
        self,
        *,
        name: str,
        field_type: CustomFieldCreateFieldType,
        field_label: str,
        field_validation: typing.Optional[str] = OMIT,
        field_options: typing.Optional[CustomFieldCreateFieldOptions] = OMIT,
        display: typing.Optional[CustomFieldCreateDisplay] = OMIT,
        display_section: typing.Optional[str] = OMIT,
        display_order: typing.Optional[int] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[CustomField]:
        """
        Creates a new employee custom field. The field name must be unique for the Employee type, at most 20 characters, and not a reserved column name. Admin only.

        Parameters
        ----------
        name : str

        field_type : CustomFieldCreateFieldType

        field_label : str

        field_validation : typing.Optional[str]

        field_options : typing.Optional[CustomFieldCreateFieldOptions]
            Options for select-type fields. Accepts a JSON string or an array of {value, label} objects (arrays are JSON-encoded server-side).

        display : typing.Optional[CustomFieldCreateDisplay]

        display_section : typing.Optional[str]

        display_order : typing.Optional[int]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[CustomField]
            Custom field created
        """
        _response = await self._client_wrapper.httpx_client.request(
            "employees/custom-fields",
            method="POST",
            json={
                "name": name,
                "field_type": field_type,
                "field_label": field_label,
                "field_validation": field_validation,
                "field_options": convert_and_respect_annotation_metadata(
                    object_=field_options, annotation=CustomFieldCreateFieldOptions, direction="write"
                ),
                "display": display,
                "display_section": display_section,
                "display_order": display_order,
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
                    CustomField,
                    parse_obj_as(
                        type_=CustomField,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_employee_custom_field_definition(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes an employee custom field definition by id. This cascades to and removes all stored values of that field across employees. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/custom-fields/{encode_path_param(id)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def get_employee_custom_field_values(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[typing.List[CustomFieldValue]]:
        """
        Returns all custom field values set for a specific employee. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[typing.List[CustomFieldValue]]
            List of custom field values for the employee
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields",
            method="GET",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                _data = typing.cast(
                    typing.List[CustomFieldValue],
                    parse_obj_as(
                        type_=typing.List[CustomFieldValue],
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def set_employee_custom_field_value(
        self,
        id: int,
        name: str,
        *,
        value: PutEmployeesIdCustomFieldsNameRequestValue,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> AsyncHttpResponse[PutEmployeesIdCustomFieldsNameResponse]:
        """
        Sets or updates the value of a custom field for an employee. The field must already be defined for the Employee type. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        name : str
            The custom field name (as defined in the CustomField definition)

        value : PutEmployeesIdCustomFieldsNameRequestValue
            The value to store. For multi-select fields, pass an array (it is JSON-encoded server-side).

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[PutEmployeesIdCustomFieldsNameResponse]
            Value saved
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields/{encode_path_param(name)}",
            method="PUT",
            json={
                "value": convert_and_respect_annotation_metadata(
                    object_=value, annotation=PutEmployeesIdCustomFieldsNameRequestValue, direction="write"
                ),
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
                    PutEmployeesIdCustomFieldsNameResponse,
                    parse_obj_as(
                        type_=PutEmployeesIdCustomFieldsNameResponse,
                        object_=_response.json(),
                    ),
                )
                return AsyncHttpResponse(response=_response, data=_data)
            if _response.status_code == 400:
                raise BadRequestError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)

    async def delete_employee_custom_field_value(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> AsyncHttpResponse[None]:
        """
        Deletes the stored value of a custom field for an employee. The field definition itself is left untouched. Admin only.

        Parameters
        ----------
        id : int
            Resource ID

        name : str
            The custom field name

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        AsyncHttpResponse[None]
        """
        _response = await self._client_wrapper.httpx_client.request(
            f"employees/{encode_path_param(id)}/custom-fields/{encode_path_param(name)}",
            method="DELETE",
            request_options=request_options,
        )
        try:
            if 200 <= _response.status_code < 300:
                return AsyncHttpResponse(response=_response, data=None)
            if _response.status_code == 403:
                raise ForbiddenError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            if _response.status_code == 404:
                raise NotFoundError(
                    headers=dict(_response.headers),
                    body=typing.cast(
                        typing.Any,
                        parse_obj_as(
                            type_=typing.Any,
                            object_=_response.json(),
                        ),
                    ),
                )
            _response_json = _response.json()
        except JSONDecodeError:
            raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response.text)
        except ValidationError as e:
            raise ParsingError(
                status_code=_response.status_code, headers=dict(_response.headers), body=_response.json(), cause=e
            )
        raise ApiError(status_code=_response.status_code, headers=dict(_response.headers), body=_response_json)
