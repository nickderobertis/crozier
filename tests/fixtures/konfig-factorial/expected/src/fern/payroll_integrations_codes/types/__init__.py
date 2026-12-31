



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_v2payroll_integrations_codes_id_find_employee_request_integration import (
        GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration,
    )
    from .get_v2payroll_integrations_codes_request_integration import GetV2PayrollIntegrationsCodesRequestIntegration
    from .post_v2payroll_integrations_codes_request_codeable_type import (
        PostV2PayrollIntegrationsCodesRequestCodeableType,
    )
    from .post_v2payroll_integrations_codes_request_integration import PostV2PayrollIntegrationsCodesRequestIntegration
_dynamic_imports: typing.Dict[str, str] = {
    "GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration": ".get_v2payroll_integrations_codes_id_find_employee_request_integration",
    "GetV2PayrollIntegrationsCodesRequestIntegration": ".get_v2payroll_integrations_codes_request_integration",
    "PostV2PayrollIntegrationsCodesRequestCodeableType": ".post_v2payroll_integrations_codes_request_codeable_type",
    "PostV2PayrollIntegrationsCodesRequestIntegration": ".post_v2payroll_integrations_codes_request_integration",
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
    "GetV2PayrollIntegrationsCodesIdFindEmployeeRequestIntegration",
    "GetV2PayrollIntegrationsCodesRequestIntegration",
    "PostV2PayrollIntegrationsCodesRequestCodeableType",
    "PostV2PayrollIntegrationsCodesRequestIntegration",
]
