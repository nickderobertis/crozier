



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_payroll_config_payrolls_id_payslips_employee_id_download_response import (
        GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse,
    )
    from .get_payroll_config_payrolls_id_payslips_response import GetPayrollConfigPayrollsIdPayslipsResponse
    from .get_payroll_config_payslip_templates_default_design_id_response import (
        GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse,
    )
    from .post_payroll_config_clear_request_targets_item import PostPayrollConfigClearRequestTargetsItem
    from .post_payroll_config_clear_response import PostPayrollConfigClearResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse": ".get_payroll_config_payrolls_id_payslips_employee_id_download_response",
    "GetPayrollConfigPayrollsIdPayslipsResponse": ".get_payroll_config_payrolls_id_payslips_response",
    "GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse": ".get_payroll_config_payslip_templates_default_design_id_response",
    "PostPayrollConfigClearRequestTargetsItem": ".post_payroll_config_clear_request_targets_item",
    "PostPayrollConfigClearResponse": ".post_payroll_config_clear_response",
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
    "GetPayrollConfigPayrollsIdPayslipsEmployeeIdDownloadResponse",
    "GetPayrollConfigPayrollsIdPayslipsResponse",
    "GetPayrollConfigPayslipTemplatesDefaultDesignIdResponse",
    "PostPayrollConfigClearRequestTargetsItem",
    "PostPayrollConfigClearResponse",
]
