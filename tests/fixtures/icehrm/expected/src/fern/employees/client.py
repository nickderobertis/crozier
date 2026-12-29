

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.attendance import Attendance
from ..types.custom_field import CustomField
from ..types.custom_field_value import CustomFieldValue
from ..types.employee import Employee
from ..types.employee_gender import EmployeeGender
from ..types.employee_status import EmployeeStatus
from .raw_client import AsyncRawEmployeesClient, RawEmployeesClient
from .types.custom_field_create_display import CustomFieldCreateDisplay
from .types.custom_field_create_field_options import CustomFieldCreateFieldOptions
from .types.custom_field_create_field_type import CustomFieldCreateFieldType
from .types.put_employees_id_custom_fields_name_request_value import PutEmployeesIdCustomFieldsNameRequestValue
from .types.put_employees_id_custom_fields_name_response import PutEmployeesIdCustomFieldsNameResponse


OMIT = typing.cast(typing.Any, ...)


class EmployeesClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawEmployeesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawEmployeesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawEmployeesClient
        """
        return self._raw_client

    def get_all_employees(self, *, request_options: typing.Optional[RequestOptions] = None) -> typing.List[Employee]:
        """
        Retrieve list of all employees

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Employee]
            List of employees

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_all_employees()
        """
        _response = self._raw_client.get_all_employees(request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.create_employee()
        """
        _response = self._raw_client.create_employee(
            id=id,
            employee_id=employee_id,
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            nationality=nationality,
            birthday=birthday,
            gender=gender,
            marital_status=marital_status,
            ssn_num=ssn_num,
            nic_num=nic_num,
            other_id=other_id,
            driving_license=driving_license,
            employment_status=employment_status,
            job_title=job_title,
            pay_grade=pay_grade,
            work_station_id=work_station_id,
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            province=province,
            postal_code=postal_code,
            home_phone=home_phone,
            mobile_phone=mobile_phone,
            work_phone=work_phone,
            work_email=work_email,
            private_email=private_email,
            joined_date=joined_date,
            confirmation_date=confirmation_date,
            supervisor=supervisor,
            indirect_supervisors=indirect_supervisors,
            department=department,
            termination_date=termination_date,
            status=status,
            approver1=approver1,
            approver2=approver2,
            approver3=approver3,
            request_options=request_options,
        )
        return _response.data

    def get_current_employee(self, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Get the employee record for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            Current employee data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_current_employee()
        """
        _response = self._raw_client.get_current_employee(request_options=request_options)
        return _response.data

    def get_employee_by_id(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            Employee data

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_by_id(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_by_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.update_employee(
            id_=1,
        )
        """
        _response = self._raw_client.update_employee(
            id_,
            id=id,
            employee_id=employee_id,
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            nationality=nationality,
            birthday=birthday,
            gender=gender,
            marital_status=marital_status,
            ssn_num=ssn_num,
            nic_num=nic_num,
            other_id=other_id,
            driving_license=driving_license,
            employment_status=employment_status,
            job_title=job_title,
            pay_grade=pay_grade,
            work_station_id=work_station_id,
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            province=province,
            postal_code=postal_code,
            home_phone=home_phone,
            mobile_phone=mobile_phone,
            work_phone=work_phone,
            work_email=work_email,
            private_email=private_email,
            joined_date=joined_date,
            confirmation_date=confirmation_date,
            supervisor=supervisor,
            indirect_supervisors=indirect_supervisors,
            department=department,
            termination_date=termination_date,
            status=status,
            approver1=approver1,
            approver2=approver2,
            approver3=approver3,
            request_options=request_options,
        )
        return _response.data

    def delete_employee(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.delete_employee(
            id=1,
        )
        """
        _response = self._raw_client.delete_employee(id, request_options=request_options)
        return _response.data

    def get_employee_skills(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_skills(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_skills(id, request_options=request_options)
        return _response.data

    def get_employee_education_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_education_records(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_education_records(id, request_options=request_options)
        return _response.data

    def get_employee_certifications(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_certifications(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_certifications(id, request_options=request_options)
        return _response.data

    def get_employee_languages(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_languages(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_languages(id, request_options=request_options)
        return _response.data

    def get_employee_status_message(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_status_message(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_status_message(id, request_options=request_options)
        return _response.data

    def set_employee_status_message(
        self, id: int, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.set_employee_status_message(
            id=1,
        )
        """
        _response = self._raw_client.set_employee_status_message(id, status=status, request_options=request_options)
        return _response.data

    def get_employee_attendance_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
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
        typing.List[Attendance]
            List of attendance records

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_attendance_records(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_attendance_records(id, request_options=request_options)
        return _response.data

    def get_employee_attendance_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_attendance_summary(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_attendance_summary(id, request_options=request_options)
        return _response.data

    def get_employee_leave_requests(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_leave_requests(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_leave_requests(id, request_options=request_options)
        return _response.data

    def get_employee_leave_summary(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_leave_summary(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_leave_summary(id, request_options=request_options)
        return _response.data

    def create_user_account_for_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.create_user_account_for_employee(
            id=1,
        )
        """
        _response = self._raw_client.create_user_account_for_employee(id, request_options=request_options)
        return _response.data

    def list_employee_custom_field_definitions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomField]:
        """
        Returns all employee custom field definitions (type = "Employee"), ordered by display order. Admin only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomField]
            List of custom field definitions

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.list_employee_custom_field_definitions()
        """
        _response = self._raw_client.list_employee_custom_field_definitions(request_options=request_options)
        return _response.data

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
    ) -> CustomField:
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
        CustomField
            Custom field created

        Examples
        --------
        from fern.employees import CustomFieldCreateFieldType

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.create_employee_custom_field_definition(
            name="sg_residency",
            field_type=CustomFieldCreateFieldType.TEXT,
            field_label="Residency Status",
        )
        """
        _response = self._raw_client.create_employee_custom_field_definition(
            name=name,
            field_type=field_type,
            field_label=field_label,
            field_validation=field_validation,
            field_options=field_options,
            display=display,
            display_section=display_section,
            display_order=display_order,
            request_options=request_options,
        )
        return _response.data

    def delete_employee_custom_field_definition(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.delete_employee_custom_field_definition(
            id=1,
        )
        """
        _response = self._raw_client.delete_employee_custom_field_definition(id, request_options=request_options)
        return _response.data

    def get_employee_custom_field_values(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomFieldValue]:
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
        typing.List[CustomFieldValue]
            List of custom field values for the employee

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.get_employee_custom_field_values(
            id=1,
        )
        """
        _response = self._raw_client.get_employee_custom_field_values(id, request_options=request_options)
        return _response.data

    def set_employee_custom_field_value(
        self,
        id: int,
        name: str,
        *,
        value: PutEmployeesIdCustomFieldsNameRequestValue,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutEmployeesIdCustomFieldsNameResponse:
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
        PutEmployeesIdCustomFieldsNameResponse
            Value saved

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.set_employee_custom_field_value(
            id=1,
            name="name",
            value="value",
        )
        """
        _response = self._raw_client.set_employee_custom_field_value(
            id, name, value=value, request_options=request_options
        )
        return _response.data

    def delete_employee_custom_field_value(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.employees.delete_employee_custom_field_value(
            id=1,
            name="name",
        )
        """
        _response = self._raw_client.delete_employee_custom_field_value(id, name, request_options=request_options)
        return _response.data


class AsyncEmployeesClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawEmployeesClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawEmployeesClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawEmployeesClient
        """
        return self._raw_client

    async def get_all_employees(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Employee]:
        """
        Retrieve list of all employees

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[Employee]
            List of employees

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_all_employees()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_employees(request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.create_employee()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_employee(
            id=id,
            employee_id=employee_id,
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            nationality=nationality,
            birthday=birthday,
            gender=gender,
            marital_status=marital_status,
            ssn_num=ssn_num,
            nic_num=nic_num,
            other_id=other_id,
            driving_license=driving_license,
            employment_status=employment_status,
            job_title=job_title,
            pay_grade=pay_grade,
            work_station_id=work_station_id,
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            province=province,
            postal_code=postal_code,
            home_phone=home_phone,
            mobile_phone=mobile_phone,
            work_phone=work_phone,
            work_email=work_email,
            private_email=private_email,
            joined_date=joined_date,
            confirmation_date=confirmation_date,
            supervisor=supervisor,
            indirect_supervisors=indirect_supervisors,
            department=department,
            termination_date=termination_date,
            status=status,
            approver1=approver1,
            approver2=approver2,
            approver3=approver3,
            request_options=request_options,
        )
        return _response.data

    async def get_current_employee(self, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Get the employee record for the authenticated user

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            Current employee data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_current_employee()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_current_employee(request_options=request_options)
        return _response.data

    async def get_employee_by_id(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> Employee:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        Employee
            Employee data

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_by_id(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_by_id(id, request_options=request_options)
        return _response.data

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
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.update_employee(
                id_=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_employee(
            id_,
            id=id,
            employee_id=employee_id,
            first_name=first_name,
            middle_name=middle_name,
            last_name=last_name,
            nationality=nationality,
            birthday=birthday,
            gender=gender,
            marital_status=marital_status,
            ssn_num=ssn_num,
            nic_num=nic_num,
            other_id=other_id,
            driving_license=driving_license,
            employment_status=employment_status,
            job_title=job_title,
            pay_grade=pay_grade,
            work_station_id=work_station_id,
            address1=address1,
            address2=address2,
            city=city,
            country=country,
            province=province,
            postal_code=postal_code,
            home_phone=home_phone,
            mobile_phone=mobile_phone,
            work_phone=work_phone,
            work_email=work_email,
            private_email=private_email,
            joined_date=joined_date,
            confirmation_date=confirmation_date,
            supervisor=supervisor,
            indirect_supervisors=indirect_supervisors,
            department=department,
            termination_date=termination_date,
            status=status,
            approver1=approver1,
            approver2=approver2,
            approver3=approver3,
            request_options=request_options,
        )
        return _response.data

    async def delete_employee(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.delete_employee(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_employee(id, request_options=request_options)
        return _response.data

    async def get_employee_skills(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_skills(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_skills(id, request_options=request_options)
        return _response.data

    async def get_employee_education_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_education_records(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_education_records(id, request_options=request_options)
        return _response.data

    async def get_employee_certifications(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_certifications(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_certifications(id, request_options=request_options)
        return _response.data

    async def get_employee_languages(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_languages(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_languages(id, request_options=request_options)
        return _response.data

    async def get_employee_status_message(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_status_message(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_status_message(id, request_options=request_options)
        return _response.data

    async def set_employee_status_message(
        self, id: int, *, status: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.set_employee_status_message(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_employee_status_message(
            id, status=status, request_options=request_options
        )
        return _response.data

    async def get_employee_attendance_records(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[Attendance]:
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
        typing.List[Attendance]
            List of attendance records

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_attendance_records(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_attendance_records(id, request_options=request_options)
        return _response.data

    async def get_employee_attendance_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_attendance_summary(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_attendance_summary(id, request_options=request_options)
        return _response.data

    async def get_employee_leave_requests(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_leave_requests(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_leave_requests(id, request_options=request_options)
        return _response.data

    async def get_employee_leave_summary(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_leave_summary(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_leave_summary(id, request_options=request_options)
        return _response.data

    async def create_user_account_for_employee(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.create_user_account_for_employee(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_user_account_for_employee(id, request_options=request_options)
        return _response.data

    async def list_employee_custom_field_definitions(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomField]:
        """
        Returns all employee custom field definitions (type = "Employee"), ordered by display order. Admin only.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[CustomField]
            List of custom field definitions

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.list_employee_custom_field_definitions()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_employee_custom_field_definitions(request_options=request_options)
        return _response.data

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
    ) -> CustomField:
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
        CustomField
            Custom field created

        Examples
        --------
        import asyncio

        from fern.employees import CustomFieldCreateFieldType

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.create_employee_custom_field_definition(
                name="sg_residency",
                field_type=CustomFieldCreateFieldType.TEXT,
                field_label="Residency Status",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_employee_custom_field_definition(
            name=name,
            field_type=field_type,
            field_label=field_label,
            field_validation=field_validation,
            field_options=field_options,
            display=display,
            display_section=display_section,
            display_order=display_order,
            request_options=request_options,
        )
        return _response.data

    async def delete_employee_custom_field_definition(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.delete_employee_custom_field_definition(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_employee_custom_field_definition(id, request_options=request_options)
        return _response.data

    async def get_employee_custom_field_values(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[CustomFieldValue]:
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
        typing.List[CustomFieldValue]
            List of custom field values for the employee

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.get_employee_custom_field_values(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employee_custom_field_values(id, request_options=request_options)
        return _response.data

    async def set_employee_custom_field_value(
        self,
        id: int,
        name: str,
        *,
        value: PutEmployeesIdCustomFieldsNameRequestValue,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PutEmployeesIdCustomFieldsNameResponse:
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
        PutEmployeesIdCustomFieldsNameResponse
            Value saved

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.set_employee_custom_field_value(
                id=1,
                name="name",
                value="value",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.set_employee_custom_field_value(
            id, name, value=value, request_options=request_options
        )
        return _response.data

    async def delete_employee_custom_field_value(
        self, id: int, name: str, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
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
        None

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.employees.delete_employee_custom_field_value(
                id=1,
                name="name",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_employee_custom_field_value(id, name, request_options=request_options)
        return _response.data
