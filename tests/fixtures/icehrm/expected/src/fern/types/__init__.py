



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .attendance import Attendance
    from .custom_field import CustomField
    from .custom_field_display import CustomFieldDisplay
    from .custom_field_field_type import CustomFieldFieldType
    from .custom_field_value import CustomFieldValue
    from .employee import Employee
    from .employee_gender import EmployeeGender
    from .employee_leave import EmployeeLeave
    from .employee_leave_status import EmployeeLeaveStatus
    from .employee_ref import EmployeeRef
    from .employee_salary import EmployeeSalary
    from .employee_status import EmployeeStatus
    from .error import Error
    from .error_error_item_item import ErrorErrorItemItem
    from .expense import Expense
    from .expense_category import ExpenseCategory
    from .expense_category_pre_approve import ExpenseCategoryPreApprove
    from .expense_status import ExpenseStatus
    from .leave_period import LeavePeriod
    from .leave_period_status import LeavePeriodStatus
    from .leave_type import LeaveType
    from .leave_type_apply_beyond_current import LeaveTypeApplyBeyondCurrent
    from .leave_type_carried_forward import LeaveTypeCarriedForward
    from .leave_type_employee_can_apply import LeaveTypeEmployeeCanApply
    from .leave_type_leave_accrue import LeaveTypeLeaveAccrue
    from .leave_type_supervisor_leave_assign import LeaveTypeSupervisorLeaveAssign
    from .payment_method import PaymentMethod
    from .payroll_backup import PayrollBackup
    from .payroll_backup_section import PayrollBackupSection
    from .payroll_group import PayrollGroup
    from .payslip import Payslip
    from .project import Project
    from .project_status import ProjectStatus
    from .salary_component import SalaryComponent
    from .salary_component_type import SalaryComponentType
    from .task_assignment_input import TaskAssignmentInput
    from .task_list import TaskList
    from .task_list_assignees_item import TaskListAssigneesItem
    from .task_list_assignees_item_status import TaskListAssigneesItemStatus
    from .task_list_status import TaskListStatus
    from .task_list_task import TaskListTask
    from .task_list_task_input import TaskListTaskInput
    from .task_list_task_input_checked import TaskListTaskInputChecked
    from .time_entry import TimeEntry
    from .time_entry_project import TimeEntryProject
    from .time_entry_project_display import TimeEntryProjectDisplay
    from .time_entry_status import TimeEntryStatus
    from .timesheet import Timesheet
    from .timesheet_days_item import TimesheetDaysItem
    from .timesheet_project import TimesheetProject
    from .timesheet_status import TimesheetStatus
_dynamic_imports: typing.Dict[str, str] = {
    "Attendance": ".attendance",
    "CustomField": ".custom_field",
    "CustomFieldDisplay": ".custom_field_display",
    "CustomFieldFieldType": ".custom_field_field_type",
    "CustomFieldValue": ".custom_field_value",
    "Employee": ".employee",
    "EmployeeGender": ".employee_gender",
    "EmployeeLeave": ".employee_leave",
    "EmployeeLeaveStatus": ".employee_leave_status",
    "EmployeeRef": ".employee_ref",
    "EmployeeSalary": ".employee_salary",
    "EmployeeStatus": ".employee_status",
    "Error": ".error",
    "ErrorErrorItemItem": ".error_error_item_item",
    "Expense": ".expense",
    "ExpenseCategory": ".expense_category",
    "ExpenseCategoryPreApprove": ".expense_category_pre_approve",
    "ExpenseStatus": ".expense_status",
    "LeavePeriod": ".leave_period",
    "LeavePeriodStatus": ".leave_period_status",
    "LeaveType": ".leave_type",
    "LeaveTypeApplyBeyondCurrent": ".leave_type_apply_beyond_current",
    "LeaveTypeCarriedForward": ".leave_type_carried_forward",
    "LeaveTypeEmployeeCanApply": ".leave_type_employee_can_apply",
    "LeaveTypeLeaveAccrue": ".leave_type_leave_accrue",
    "LeaveTypeSupervisorLeaveAssign": ".leave_type_supervisor_leave_assign",
    "PaymentMethod": ".payment_method",
    "PayrollBackup": ".payroll_backup",
    "PayrollBackupSection": ".payroll_backup_section",
    "PayrollGroup": ".payroll_group",
    "Payslip": ".payslip",
    "Project": ".project",
    "ProjectStatus": ".project_status",
    "SalaryComponent": ".salary_component",
    "SalaryComponentType": ".salary_component_type",
    "TaskAssignmentInput": ".task_assignment_input",
    "TaskList": ".task_list",
    "TaskListAssigneesItem": ".task_list_assignees_item",
    "TaskListAssigneesItemStatus": ".task_list_assignees_item_status",
    "TaskListStatus": ".task_list_status",
    "TaskListTask": ".task_list_task",
    "TaskListTaskInput": ".task_list_task_input",
    "TaskListTaskInputChecked": ".task_list_task_input_checked",
    "TimeEntry": ".time_entry",
    "TimeEntryProject": ".time_entry_project",
    "TimeEntryProjectDisplay": ".time_entry_project_display",
    "TimeEntryStatus": ".time_entry_status",
    "Timesheet": ".timesheet",
    "TimesheetDaysItem": ".timesheet_days_item",
    "TimesheetProject": ".timesheet_project",
    "TimesheetStatus": ".timesheet_status",
}


def __getattr__(attr_name: str) -> typing.Any:
    module_name = _dynamic_imports.get(attr_name)
    if module_name is None:
        raise AttributeError(f"No {attr_name} found in _dynamic_imports for module name -> {__name__}")
    try:
        module = import_module(module_name, __package__)
        if module_name == f".{attr_name}":
            return module
        else:
            return getattr(module, attr_name)
    except ImportError as e:
        raise ImportError(f"Failed to import {attr_name} from {module_name}: {e}") from e
    except AttributeError as e:
        raise AttributeError(f"Failed to get {attr_name} from {module_name}: {e}") from e


def __dir__():
    lazy_attrs = list(_dynamic_imports.keys())
    return sorted(lazy_attrs)


__all__ = [
    "Attendance",
    "CustomField",
    "CustomFieldDisplay",
    "CustomFieldFieldType",
    "CustomFieldValue",
    "Employee",
    "EmployeeGender",
    "EmployeeLeave",
    "EmployeeLeaveStatus",
    "EmployeeRef",
    "EmployeeSalary",
    "EmployeeStatus",
    "Error",
    "ErrorErrorItemItem",
    "Expense",
    "ExpenseCategory",
    "ExpenseCategoryPreApprove",
    "ExpenseStatus",
    "LeavePeriod",
    "LeavePeriodStatus",
    "LeaveType",
    "LeaveTypeApplyBeyondCurrent",
    "LeaveTypeCarriedForward",
    "LeaveTypeEmployeeCanApply",
    "LeaveTypeLeaveAccrue",
    "LeaveTypeSupervisorLeaveAssign",
    "PaymentMethod",
    "PayrollBackup",
    "PayrollBackupSection",
    "PayrollGroup",
    "Payslip",
    "Project",
    "ProjectStatus",
    "SalaryComponent",
    "SalaryComponentType",
    "TaskAssignmentInput",
    "TaskList",
    "TaskListAssigneesItem",
    "TaskListAssigneesItemStatus",
    "TaskListStatus",
    "TaskListTask",
    "TaskListTaskInput",
    "TaskListTaskInputChecked",
    "TimeEntry",
    "TimeEntryProject",
    "TimeEntryProjectDisplay",
    "TimeEntryStatus",
    "Timesheet",
    "TimesheetDaysItem",
    "TimesheetProject",
    "TimesheetStatus",
]
