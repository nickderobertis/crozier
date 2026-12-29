

import datetime as dt
import typing

from ..core.client_wrapper import AsyncClientWrapper, SyncClientWrapper
from ..core.request_options import RequestOptions
from ..types.employee_salary import EmployeeSalary
from ..types.payroll_backup import PayrollBackup
from ..types.payroll_backup_section import PayrollBackupSection
from ..types.payroll_group import PayrollGroup
from ..types.salary_component_type import SalaryComponentType
from .raw_client import AsyncRawPayrollClient, RawPayrollClient
from .types.get_payroll_config_payrolls_id_payslips_employee_id_download_response import (
    GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse,
)
from .types.get_payroll_config_payrolls_id_payslips_response import GetPayrollConfigPayrollsIdPayslipsResponse
from .types.get_payroll_config_payslip_templates_default_design_id_response import (
    GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse,
)
from .types.post_payroll_config_clear_request_targets_item import PostPayrollConfigClearRequestTargetsItem
from .types.post_payroll_config_clear_response import PostPayrollConfigClearResponse


OMIT = typing.cast(typing.Any, ...)


class PayrollClient:
    def __init__(self, *, client_wrapper: SyncClientWrapper):
        self._raw_client = RawPayrollClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> RawPayrollClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        RawPayrollClient
        """
        return self._raw_client

    def get_employees_with_payroll_status(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_employees_with_payroll_status()
        """
        _response = self._raw_client.get_employees_with_payroll_status(request_options=request_options)
        return _response.data

    def get_payroll_employees(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.get_payroll_employees(
            id=1,
        )
        """
        _response = self._raw_client.get_payroll_employees(id, request_options=request_options)
        return _response.data

    def create_update_payroll_employee(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.payroll.create_update_payroll_employee(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_payroll_employee(request=request, request_options=request_options)
        return _response.data

    def delete_payroll_employee(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.delete_payroll_employee(
            id=1,
        )
        """
        _response = self._raw_client.delete_payroll_employee(id, request_options=request_options)
        return _response.data

    def get_pay_frequencies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_pay_frequencies()
        """
        _response = self._raw_client.get_pay_frequencies(request_options=request_options)
        return _response.data

    def get_payroll_groups_deduction_groups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PayrollGroup]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PayrollGroup]
            List of payroll groups

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.get_payroll_groups_deduction_groups()
        """
        _response = self._raw_client.get_payroll_groups_deduction_groups(request_options=request_options)
        return _response.data

    def create_update_payroll_group(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayrollGroup:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollGroup
            Saved payroll group

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.create_update_payroll_group()
        """
        _response = self._raw_client.create_update_payroll_group(
            id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    def delete_payroll_group(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Blocked (400) if any payroll employee or payroll run references the group.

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
        client.payroll.delete_payroll_group(
            id=1,
        )
        """
        _response = self._raw_client.delete_payroll_group(id, request_options=request_options)
        return _response.data

    def get_currencies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_currencies()
        """
        _response = self._raw_client.get_currencies(request_options=request_options)
        return _response.data

    def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_departments()
        """
        _response = self._raw_client.get_departments(request_options=request_options)
        return _response.data

    def get_payslip_templates(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_payslip_templates()
        """
        _response = self._raw_client.get_payslip_templates(request_options=request_options)
        return _response.data

    def create_update_payslip_template(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.payroll.create_update_payslip_template(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_payslip_template(request=request, request_options=request_options)
        return _response.data

    def get_payslip_template(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.get_payslip_template(
            id=1,
        )
        """
        _response = self._raw_client.get_payslip_template(id, request_options=request_options)
        return _response.data

    def delete_payslip_template(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.delete_payslip_template(
            id=1,
        )
        """
        _response = self._raw_client.delete_payslip_template(id, request_options=request_options)
        return _response.data

    def preview_payslip_template(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.preview_payslip_template(
            id=1,
        )
        """
        _response = self._raw_client.preview_payslip_template(id, request_options=request_options)
        return _response.data

    def preview_payslip_from_json(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.payroll.preview_payslip_from_json(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.preview_payslip_from_json(request=request, request_options=request_options)
        return _response.data

    def get_payroll_columns(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_payroll_columns()
        """
        _response = self._raw_client.get_payroll_columns(request_options=request_options)
        return _response.data

    def create_update_payroll_column(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.payroll.create_update_payroll_column(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_payroll_column(request=request, request_options=request_options)
        return _response.data

    def delete_payroll_column(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.delete_payroll_column(
            id=1,
        )
        """
        _response = self._raw_client.delete_payroll_column(id, request_options=request_options)
        return _response.data

    def get_calculation_hooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_calculation_hooks()
        """
        _response = self._raw_client.get_calculation_hooks(request_options=request_options)
        return _response.data

    def get_salary_components(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_salary_components()
        """
        _response = self._raw_client.get_salary_components(request_options=request_options)
        return _response.data

    def get_all_payrolls(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
        client.payroll.get_all_payrolls()
        """
        _response = self._raw_client.get_all_payrolls(request_options=request_options)
        return _response.data

    def create_update_payroll(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
        client.payroll.create_update_payroll(
            request={"key": "value"},
        )
        """
        _response = self._raw_client.create_update_payroll(request=request, request_options=request_options)
        return _response.data

    def get_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.get_payroll(
            id=1,
        )
        """
        _response = self._raw_client.get_payroll(id, request_options=request_options)
        return _response.data

    def delete_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.delete_payroll(
            id=1,
        )
        """
        _response = self._raw_client.delete_payroll(id, request_options=request_options)
        return _response.data

    def process_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.process_payroll(
            id=1,
        )
        """
        _response = self._raw_client.process_payroll(id, request_options=request_options)
        return _response.data

    def get_payroll_data_grid(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.get_payroll_data_grid(
            id=1,
        )
        """
        _response = self._raw_client.get_payroll_data_grid(id, request_options=request_options)
        return _response.data

    def update_payroll_data(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
        client.payroll.update_payroll_data(
            id=1,
            request={"key": "value"},
        )
        """
        _response = self._raw_client.update_payroll_data(id, request=request, request_options=request_options)
        return _response.data

    def generate_payslips(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Finalize payroll and generate payslips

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
        client.payroll.generate_payslips(
            id=1,
        )
        """
        _response = self._raw_client.generate_payslips(id, request_options=request_options)
        return _response.data

    def delete_payslips(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete payslips and revert to Processed status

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
        client.payroll.delete_payslips(
            id=1,
        )
        """
        _response = self._raw_client.delete_payslips(id, request_options=request_options)
        return _response.data

    def validate_calculation_script(
        self, *, script: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        script : typing.Optional[str]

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
        client.payroll.validate_calculation_script()
        """
        _response = self._raw_client.validate_calculation_script(script=script, request_options=request_options)
        return _response.data

    def reprocess_a_payroll(
        self,
        id: int,
        *,
        clear_data: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Recomputes a payroll's values and persists them (status returns to Processed). Blocked for a Completed payroll — delete its payslips first. Pass `clearData: true` to wipe existing computed/edited values for a clean recompute.

        Parameters
        ----------
        id : int
            Resource ID

        clear_data : typing.Optional[bool]
            Delete existing PayrollData rows before recomputing.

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
        client.payroll.reprocess_a_payroll(
            id=1,
        )
        """
        _response = self._raw_client.reprocess_a_payroll(id, clear_data=clear_data, request_options=request_options)
        return _response.data

    def attach_a_column_to_a_payroll(
        self, id: int, *, column_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Adds a payroll column to the run's column list (idempotent). Returns the updated payroll.

        Parameters
        ----------
        id : int
            Resource ID

        column_id : int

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
        client.payroll.attach_a_column_to_a_payroll(
            id=1,
            column_id=1,
        )
        """
        _response = self._raw_client.attach_a_column_to_a_payroll(
            id, column_id=column_id, request_options=request_options
        )
        return _response.data

    def remove_a_column_from_a_payroll(
        self, id: int, column_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        column_id : int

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
        client.payroll.remove_a_column_from_a_payroll(
            id=1,
            column_id=1,
        )
        """
        _response = self._raw_client.remove_a_column_from_a_payroll(id, column_id, request_options=request_options)
        return _response.data

    def list_generated_payslips(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayrollsIdPayslipsResponse:
        """
        Lists the generated payslip documents for a payroll, each with a signed download URL.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayrollsIdPayslipsResponse
            Payroll status and the list of generated payslips

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.list_generated_payslips(
            id=1,
        )
        """
        _response = self._raw_client.list_generated_payslips(id, request_options=request_options)
        return _response.data

    def get_a_payslip_download_url(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse:
        """
        Returns a signed download URL for one employee's generated payslip.

        Parameters
        ----------
        id : int
            Resource ID

        employee_id : int
            Employee ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse
            Signed download URL

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.get_a_payslip_download_url(
            id=1,
            employee_id=1,
        )
        """
        _response = self._raw_client.get_a_payslip_download_url(id, employee_id, request_options=request_options)
        return _response.data

    def generate_a_default_payslip_design(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse:
        """
        Builds a ready-to-use payslip design (element JSON) from a payroll's attached columns — an employee-info block plus an items table using `{{column_<id>}}` value tokens. POST the returned `design` to payroll_config/payslip-templates.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse
            Generated design plus the columns it references

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.generate_a_default_payslip_design(
            id=1,
        )
        """
        _response = self._raw_client.generate_a_default_payslip_design(id, request_options=request_options)
        return _response.data

    def list_salary_component_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SalaryComponentType]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SalaryComponentType]
            List of salary component types

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.list_salary_component_types()
        """
        _response = self._raw_client.list_salary_component_types(request_options=request_options)
        return _response.data

    def create_update_salary_component_type(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SalaryComponentType:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        code : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SalaryComponentType
            Saved component type

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.create_update_salary_component_type()
        """
        _response = self._raw_client.create_update_salary_component_type(
            id=id, code=code, name=name, request_options=request_options
        )
        return _response.data

    def delete_salary_component_type(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Blocked (400) if any salary component still references the type.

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
        client.payroll.delete_salary_component_type(
            id=1,
        )
        """
        _response = self._raw_client.delete_salary_component_type(id, request_options=request_options)
        return _response.data

    def delete_salary_component(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Blocked (400) if any employee salary references the component.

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
        client.payroll.delete_salary_component(
            id=1,
        )
        """
        _response = self._raw_client.delete_salary_component(id, request_options=request_options)
        return _response.data

    def list_employee_salary_line_items(
        self, *, employee: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EmployeeSalary]:
        """
        Parameters
        ----------
        employee : typing.Optional[int]
            Filter to a single employee's salary line items.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeSalary]
            List of employee salary records

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.list_employee_salary_line_items()
        """
        _response = self._raw_client.list_employee_salary_line_items(employee=employee, request_options=request_options)
        return _response.data

    def create_update_employee_salary(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        employee: typing.Optional[int] = OMIT,
        component: typing.Optional[int] = OMIT,
        amount: typing.Optional[float] = OMIT,
        currency: typing.Optional[int] = OMIT,
        pay_frequency: typing.Optional[str] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeSalary:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        employee : typing.Optional[int]
            Employee id.

        component : typing.Optional[int]
            SalaryComponent id.

        amount : typing.Optional[float]

        currency : typing.Optional[int]
            CurrencyType id.

        pay_frequency : typing.Optional[str]
            One of Hourly, Daily, Bi Weekly, Weekly, Semi Monthly, Monthly.

        details : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeSalary
            Saved employee salary

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.create_update_employee_salary()
        """
        _response = self._raw_client.create_update_employee_salary(
            id=id,
            employee=employee,
            component=component,
            amount=amount,
            currency=currency,
            pay_frequency=pay_frequency,
            details=details,
            request_options=request_options,
        )
        return _response.data

    def delete_employee_salary(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
        client.payroll.delete_employee_salary(
            id=1,
        )
        """
        _response = self._raw_client.delete_employee_salary(id, request_options=request_options)
        return _response.data

    def export_payroll_data_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> PayrollBackup:
        """
        Returns a JSON backup of all UI-managed payroll tables (payroll columns, payslip templates, payroll-employees, payroll runs, and computed payroll data), preserving primary keys so it can be restored exactly via the import endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollBackup
            Payroll backup

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.export_payroll_data_backup()
        """
        _response = self._raw_client.export_payroll_data_backup(request_options=request_options)
        return _response.data

    def import_restore_payroll_data(
        self,
        *,
        type: typing.Optional[str] = OMIT,
        section: typing.Optional[PayrollBackupSection] = OMIT,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[dt.datetime] = OMIT,
        counts: typing.Optional[typing.Dict[str, int]] = OMIT,
        tables: typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Restores a payroll backup produced by the export endpoint. Rows are written with REPLACE INTO in dependency order, preserving ids. Intended for a "clear existing data, then restore" workflow.

        Parameters
        ----------
        type : typing.Optional[str]

        section : typing.Optional[PayrollBackupSection]

        version : typing.Optional[int]

        exported_at : typing.Optional[dt.datetime]

        counts : typing.Optional[typing.Dict[str, int]]

        tables : typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]]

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
        client.payroll.import_restore_payroll_data()
        """
        _response = self._raw_client.import_restore_payroll_data(
            type=type,
            section=section,
            version=version,
            exported_at=exported_at,
            counts=counts,
            tables=tables,
            request_options=request_options,
        )
        return _response.data

    def export_salary_data_backup(self, *, request_options: typing.Optional[RequestOptions] = None) -> PayrollBackup:
        """
        Returns a JSON backup of all UI-managed salary tables (salary component types, salary components, and employee salary line items), preserving primary keys.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollBackup
            Salary backup

        Examples
        --------
        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.export_salary_data_backup()
        """
        _response = self._raw_client.export_salary_data_backup(request_options=request_options)
        return _response.data

    def import_restore_salary_data(
        self,
        *,
        type: typing.Optional[str] = OMIT,
        section: typing.Optional[PayrollBackupSection] = OMIT,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[dt.datetime] = OMIT,
        counts: typing.Optional[typing.Dict[str, int]] = OMIT,
        tables: typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Restores a salary backup produced by the export endpoint (REPLACE INTO, ids preserved).

        Parameters
        ----------
        type : typing.Optional[str]

        section : typing.Optional[PayrollBackupSection]

        version : typing.Optional[int]

        exported_at : typing.Optional[dt.datetime]

        counts : typing.Optional[typing.Dict[str, int]]

        tables : typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]]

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
        client.payroll.import_restore_salary_data()
        """
        _response = self._raw_client.import_restore_salary_data(
            type=type,
            section=section,
            version=version,
            exported_at=exported_at,
            counts=counts,
            tables=tables,
            request_options=request_options,
        )
        return _response.data

    def clear_payroll_data_destructive(
        self,
        *,
        targets: typing.Sequence[PostPayrollConfigClearRequestTargetsItem],
        confirm: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostPayrollConfigClearResponse:
        """
        Permanently deletes the selected categories of payroll data. Each category is opt-in via `targets`. Requires the exact confirmation phrase `DELETE PAYROLL DATA` (also enforced by the UI). Export a backup first if the data may be needed again.

        Parameters
        ----------
        targets : typing.Sequence[PostPayrollConfigClearRequestTargetsItem]
            One or more of the categories to delete.

        confirm : str
            Must equal "DELETE PAYROLL DATA".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostPayrollConfigClearResponse
            Deletion summary (rows deleted per category)

        Examples
        --------
        from fern.payroll import PostPayrollConfigClearRequestTargetsItem

        from fern import FernApi

        client = FernApi(
            token="YOUR_TOKEN",
        )
        client.payroll.clear_payroll_data_destructive(
            targets=[
                PostPayrollConfigClearRequestTargetsItem.COLUMNS,
                PostPayrollConfigClearRequestTargetsItem.PAYROLLS,
                PostPayrollConfigClearRequestTargetsItem.DESIGNS,
                PostPayrollConfigClearRequestTargetsItem.GROUPS,
            ],
            confirm="DELETE PAYROLL DATA",
        )
        """
        _response = self._raw_client.clear_payroll_data_destructive(
            targets=targets, confirm=confirm, request_options=request_options
        )
        return _response.data


class AsyncPayrollClient:
    def __init__(self, *, client_wrapper: AsyncClientWrapper):
        self._raw_client = AsyncRawPayrollClient(client_wrapper=client_wrapper)

    @property
    def with_raw_response(self) -> AsyncRawPayrollClient:
        """
        Retrieves a raw implementation of this client that returns raw responses.

        Returns
        -------
        AsyncRawPayrollClient
        """
        return self._raw_client

    async def get_employees_with_payroll_status(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_employees_with_payroll_status()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_employees_with_payroll_status(request_options=request_options)
        return _response.data

    async def get_payroll_employees(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.get_payroll_employees(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payroll_employees(id, request_options=request_options)
        return _response.data

    async def create_update_payroll_employee(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.payroll.create_update_payroll_employee(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_payroll_employee(
            request=request, request_options=request_options
        )
        return _response.data

    async def delete_payroll_employee(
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
            await client.payroll.delete_payroll_employee(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payroll_employee(id, request_options=request_options)
        return _response.data

    async def get_pay_frequencies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_pay_frequencies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_pay_frequencies(request_options=request_options)
        return _response.data

    async def get_payroll_groups_deduction_groups(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[PayrollGroup]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[PayrollGroup]
            List of payroll groups

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.get_payroll_groups_deduction_groups()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payroll_groups_deduction_groups(request_options=request_options)
        return _response.data

    async def create_update_payroll_group(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        name: typing.Optional[str] = OMIT,
        description: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PayrollGroup:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        name : typing.Optional[str]

        description : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollGroup
            Saved payroll group

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.create_update_payroll_group()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_payroll_group(
            id=id, name=name, description=description, request_options=request_options
        )
        return _response.data

    async def delete_payroll_group(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Blocked (400) if any payroll employee or payroll run references the group.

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
            await client.payroll.delete_payroll_group(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payroll_group(id, request_options=request_options)
        return _response.data

    async def get_currencies(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_currencies()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_currencies(request_options=request_options)
        return _response.data

    async def get_departments(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_departments()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_departments(request_options=request_options)
        return _response.data

    async def get_payslip_templates(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_payslip_templates()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payslip_templates(request_options=request_options)
        return _response.data

    async def create_update_payslip_template(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.payroll.create_update_payslip_template(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_payslip_template(
            request=request, request_options=request_options
        )
        return _response.data

    async def get_payslip_template(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.get_payslip_template(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payslip_template(id, request_options=request_options)
        return _response.data

    async def delete_payslip_template(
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
            await client.payroll.delete_payslip_template(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payslip_template(id, request_options=request_options)
        return _response.data

    async def preview_payslip_template(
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
            await client.payroll.preview_payslip_template(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_payslip_template(id, request_options=request_options)
        return _response.data

    async def preview_payslip_from_json(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.payroll.preview_payslip_from_json(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.preview_payslip_from_json(request=request, request_options=request_options)
        return _response.data

    async def get_payroll_columns(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_payroll_columns()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payroll_columns(request_options=request_options)
        return _response.data

    async def create_update_payroll_column(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.payroll.create_update_payroll_column(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_payroll_column(
            request=request, request_options=request_options
        )
        return _response.data

    async def delete_payroll_column(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.delete_payroll_column(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payroll_column(id, request_options=request_options)
        return _response.data

    async def get_calculation_hooks(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_calculation_hooks()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_calculation_hooks(request_options=request_options)
        return _response.data

    async def get_salary_components(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_salary_components()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_salary_components(request_options=request_options)
        return _response.data

    async def get_all_payrolls(self, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Parameters
        ----------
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
            await client.payroll.get_all_payrolls()


        asyncio.run(main())
        """
        _response = await self._raw_client.get_all_payrolls(request_options=request_options)
        return _response.data

    async def create_update_payroll(
        self, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        request : typing.Dict[str, typing.Any]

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
            await client.payroll.create_update_payroll(
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_payroll(request=request, request_options=request_options)
        return _response.data

    async def get_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.get_payroll(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payroll(id, request_options=request_options)
        return _response.data

    async def delete_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.delete_payroll(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payroll(id, request_options=request_options)
        return _response.data

    async def process_payroll(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.process_payroll(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.process_payroll(id, request_options=request_options)
        return _response.data

    async def get_payroll_data_grid(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.get_payroll_data_grid(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_payroll_data_grid(id, request_options=request_options)
        return _response.data

    async def update_payroll_data(
        self, id: int, *, request: typing.Dict[str, typing.Any], request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        request : typing.Dict[str, typing.Any]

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
            await client.payroll.update_payroll_data(
                id=1,
                request={"key": "value"},
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.update_payroll_data(id, request=request, request_options=request_options)
        return _response.data

    async def generate_payslips(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Finalize payroll and generate payslips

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
            await client.payroll.generate_payslips(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_payslips(id, request_options=request_options)
        return _response.data

    async def delete_payslips(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
        """
        Delete payslips and revert to Processed status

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
            await client.payroll.delete_payslips(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_payslips(id, request_options=request_options)
        return _response.data

    async def validate_calculation_script(
        self, *, script: typing.Optional[str] = OMIT, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        script : typing.Optional[str]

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
            await client.payroll.validate_calculation_script()


        asyncio.run(main())
        """
        _response = await self._raw_client.validate_calculation_script(script=script, request_options=request_options)
        return _response.data

    async def reprocess_a_payroll(
        self,
        id: int,
        *,
        clear_data: typing.Optional[bool] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Recomputes a payroll's values and persists them (status returns to Processed). Blocked for a Completed payroll — delete its payslips first. Pass `clearData: true` to wipe existing computed/edited values for a clean recompute.

        Parameters
        ----------
        id : int
            Resource ID

        clear_data : typing.Optional[bool]
            Delete existing PayrollData rows before recomputing.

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
            await client.payroll.reprocess_a_payroll(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.reprocess_a_payroll(
            id, clear_data=clear_data, request_options=request_options
        )
        return _response.data

    async def attach_a_column_to_a_payroll(
        self, id: int, *, column_id: int, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Adds a payroll column to the run's column list (idempotent). Returns the updated payroll.

        Parameters
        ----------
        id : int
            Resource ID

        column_id : int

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
            await client.payroll.attach_a_column_to_a_payroll(
                id=1,
                column_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.attach_a_column_to_a_payroll(
            id, column_id=column_id, request_options=request_options
        )
        return _response.data

    async def remove_a_column_from_a_payroll(
        self, id: int, column_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Parameters
        ----------
        id : int
            Resource ID

        column_id : int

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
            await client.payroll.remove_a_column_from_a_payroll(
                id=1,
                column_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.remove_a_column_from_a_payroll(
            id, column_id, request_options=request_options
        )
        return _response.data

    async def list_generated_payslips(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayrollsIdPayslipsResponse:
        """
        Lists the generated payslip documents for a payroll, each with a signed download URL.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayrollsIdPayslipsResponse
            Payroll status and the list of generated payslips

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.list_generated_payslips(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.list_generated_payslips(id, request_options=request_options)
        return _response.data

    async def get_a_payslip_download_url(
        self, id: int, employee_id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse:
        """
        Returns a signed download URL for one employee's generated payslip.

        Parameters
        ----------
        id : int
            Resource ID

        employee_id : int
            Employee ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse
            Signed download URL

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.get_a_payslip_download_url(
                id=1,
                employee_id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.get_a_payslip_download_url(id, employee_id, request_options=request_options)
        return _response.data

    async def generate_a_default_payslip_design(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse:
        """
        Builds a ready-to-use payslip design (element JSON) from a payroll's attached columns — an employee-info block plus an items table using `{{column_<id>}}` value tokens. POST the returned `design` to payroll_config/payslip-templates.

        Parameters
        ----------
        id : int
            Resource ID

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse
            Generated design plus the columns it references

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.generate_a_default_payslip_design(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.generate_a_default_payslip_design(id, request_options=request_options)
        return _response.data

    async def list_salary_component_types(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[SalaryComponentType]:
        """
        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[SalaryComponentType]
            List of salary component types

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.list_salary_component_types()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_salary_component_types(request_options=request_options)
        return _response.data

    async def create_update_salary_component_type(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        code: typing.Optional[str] = OMIT,
        name: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> SalaryComponentType:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        code : typing.Optional[str]

        name : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        SalaryComponentType
            Saved component type

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.create_update_salary_component_type()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_salary_component_type(
            id=id, code=code, name=name, request_options=request_options
        )
        return _response.data

    async def delete_salary_component_type(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Blocked (400) if any salary component still references the type.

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
            await client.payroll.delete_salary_component_type(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_salary_component_type(id, request_options=request_options)
        return _response.data

    async def delete_salary_component(
        self, id: int, *, request_options: typing.Optional[RequestOptions] = None
    ) -> None:
        """
        Blocked (400) if any employee salary references the component.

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
            await client.payroll.delete_salary_component(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_salary_component(id, request_options=request_options)
        return _response.data

    async def list_employee_salary_line_items(
        self, *, employee: typing.Optional[int] = None, request_options: typing.Optional[RequestOptions] = None
    ) -> typing.List[EmployeeSalary]:
        """
        Parameters
        ----------
        employee : typing.Optional[int]
            Filter to a single employee's salary line items.

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        typing.List[EmployeeSalary]
            List of employee salary records

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.list_employee_salary_line_items()


        asyncio.run(main())
        """
        _response = await self._raw_client.list_employee_salary_line_items(
            employee=employee, request_options=request_options
        )
        return _response.data

    async def create_update_employee_salary(
        self,
        *,
        id: typing.Optional[int] = OMIT,
        employee: typing.Optional[int] = OMIT,
        component: typing.Optional[int] = OMIT,
        amount: typing.Optional[float] = OMIT,
        currency: typing.Optional[int] = OMIT,
        pay_frequency: typing.Optional[str] = OMIT,
        details: typing.Optional[str] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> EmployeeSalary:
        """
        Parameters
        ----------
        id : typing.Optional[int]

        employee : typing.Optional[int]
            Employee id.

        component : typing.Optional[int]
            SalaryComponent id.

        amount : typing.Optional[float]

        currency : typing.Optional[int]
            CurrencyType id.

        pay_frequency : typing.Optional[str]
            One of Hourly, Daily, Bi Weekly, Weekly, Semi Monthly, Monthly.

        details : typing.Optional[str]

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        EmployeeSalary
            Saved employee salary

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.create_update_employee_salary()


        asyncio.run(main())
        """
        _response = await self._raw_client.create_update_employee_salary(
            id=id,
            employee=employee,
            component=component,
            amount=amount,
            currency=currency,
            pay_frequency=pay_frequency,
            details=details,
            request_options=request_options,
        )
        return _response.data

    async def delete_employee_salary(self, id: int, *, request_options: typing.Optional[RequestOptions] = None) -> None:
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
            await client.payroll.delete_employee_salary(
                id=1,
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.delete_employee_salary(id, request_options=request_options)
        return _response.data

    async def export_payroll_data_backup(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PayrollBackup:
        """
        Returns a JSON backup of all UI-managed payroll tables (payroll columns, payslip templates, payroll-employees, payroll runs, and computed payroll data), preserving primary keys so it can be restored exactly via the import endpoint.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollBackup
            Payroll backup

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.export_payroll_data_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_payroll_data_backup(request_options=request_options)
        return _response.data

    async def import_restore_payroll_data(
        self,
        *,
        type: typing.Optional[str] = OMIT,
        section: typing.Optional[PayrollBackupSection] = OMIT,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[dt.datetime] = OMIT,
        counts: typing.Optional[typing.Dict[str, int]] = OMIT,
        tables: typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Restores a payroll backup produced by the export endpoint. Rows are written with REPLACE INTO in dependency order, preserving ids. Intended for a "clear existing data, then restore" workflow.

        Parameters
        ----------
        type : typing.Optional[str]

        section : typing.Optional[PayrollBackupSection]

        version : typing.Optional[int]

        exported_at : typing.Optional[dt.datetime]

        counts : typing.Optional[typing.Dict[str, int]]

        tables : typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]]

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
            await client.payroll.import_restore_payroll_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_restore_payroll_data(
            type=type,
            section=section,
            version=version,
            exported_at=exported_at,
            counts=counts,
            tables=tables,
            request_options=request_options,
        )
        return _response.data

    async def export_salary_data_backup(
        self, *, request_options: typing.Optional[RequestOptions] = None
    ) -> PayrollBackup:
        """
        Returns a JSON backup of all UI-managed salary tables (salary component types, salary components, and employee salary line items), preserving primary keys.

        Parameters
        ----------
        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PayrollBackup
            Salary backup

        Examples
        --------
        import asyncio

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.export_salary_data_backup()


        asyncio.run(main())
        """
        _response = await self._raw_client.export_salary_data_backup(request_options=request_options)
        return _response.data

    async def import_restore_salary_data(
        self,
        *,
        type: typing.Optional[str] = OMIT,
        section: typing.Optional[PayrollBackupSection] = OMIT,
        version: typing.Optional[int] = OMIT,
        exported_at: typing.Optional[dt.datetime] = OMIT,
        counts: typing.Optional[typing.Dict[str, int]] = OMIT,
        tables: typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]] = OMIT,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> None:
        """
        Restores a salary backup produced by the export endpoint (REPLACE INTO, ids preserved).

        Parameters
        ----------
        type : typing.Optional[str]

        section : typing.Optional[PayrollBackupSection]

        version : typing.Optional[int]

        exported_at : typing.Optional[dt.datetime]

        counts : typing.Optional[typing.Dict[str, int]]

        tables : typing.Optional[typing.Dict[str, typing.Sequence[typing.Dict[str, typing.Any]]]]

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
            await client.payroll.import_restore_salary_data()


        asyncio.run(main())
        """
        _response = await self._raw_client.import_restore_salary_data(
            type=type,
            section=section,
            version=version,
            exported_at=exported_at,
            counts=counts,
            tables=tables,
            request_options=request_options,
        )
        return _response.data

    async def clear_payroll_data_destructive(
        self,
        *,
        targets: typing.Sequence[PostPayrollConfigClearRequestTargetsItem],
        confirm: str,
        request_options: typing.Optional[RequestOptions] = None,
    ) -> PostPayrollConfigClearResponse:
        """
        Permanently deletes the selected categories of payroll data. Each category is opt-in via `targets`. Requires the exact confirmation phrase `DELETE PAYROLL DATA` (also enforced by the UI). Export a backup first if the data may be needed again.

        Parameters
        ----------
        targets : typing.Sequence[PostPayrollConfigClearRequestTargetsItem]
            One or more of the categories to delete.

        confirm : str
            Must equal "DELETE PAYROLL DATA".

        request_options : typing.Optional[RequestOptions]
            Request-specific configuration.

        Returns
        -------
        PostPayrollConfigClearResponse
            Deletion summary (rows deleted per category)

        Examples
        --------
        import asyncio

        from fern.payroll import PostPayrollConfigClearRequestTargetsItem

        from fern import AsyncFernApi

        client = AsyncFernApi(
            token="YOUR_TOKEN",
        )


        async def main() -> None:
            await client.payroll.clear_payroll_data_destructive(
                targets=[
                    PostPayrollConfigClearRequestTargetsItem.COLUMNS,
                    PostPayrollConfigClearRequestTargetsItem.PAYROLLS,
                    PostPayrollConfigClearRequestTargetsItem.DESIGNS,
                    PostPayrollConfigClearRequestTargetsItem.GROUPS,
                ],
                confirm="DELETE PAYROLL DATA",
            )


        asyncio.run(main())
        """
        _response = await self._raw_client.clear_payroll_data_destructive(
            targets=targets, confirm=confirm, request_options=request_options
        )
        return _response.data
