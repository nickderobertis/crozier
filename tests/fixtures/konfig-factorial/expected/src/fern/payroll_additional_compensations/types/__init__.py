



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_v1payroll_compensations_request_calculation import PostV1PayrollCompensationsRequestCalculation
    from .post_v1payroll_compensations_request_compensation_type import (
        PostV1PayrollCompensationsRequestCompensationType,
    )
    from .post_v1payroll_compensations_request_recurrence import PostV1PayrollCompensationsRequestRecurrence
    from .post_v1payroll_compensations_request_unit import PostV1PayrollCompensationsRequestUnit
    from .put_v1payroll_compensations_id_request_calculation import PutV1PayrollCompensationsIdRequestCalculation
    from .put_v1payroll_compensations_id_request_compensation_type import (
        PutV1PayrollCompensationsIdRequestCompensationType,
    )
    from .put_v1payroll_compensations_id_request_recurrence import PutV1PayrollCompensationsIdRequestRecurrence
    from .put_v1payroll_compensations_id_request_unit import PutV1PayrollCompensationsIdRequestUnit
_dynamic_imports: typing.Dict[str, str] = {
    "PostV1PayrollCompensationsRequestCalculation": ".post_v1payroll_compensations_request_calculation",
    "PostV1PayrollCompensationsRequestCompensationType": ".post_v1payroll_compensations_request_compensation_type",
    "PostV1PayrollCompensationsRequestRecurrence": ".post_v1payroll_compensations_request_recurrence",
    "PostV1PayrollCompensationsRequestUnit": ".post_v1payroll_compensations_request_unit",
    "PutV1PayrollCompensationsIdRequestCalculation": ".put_v1payroll_compensations_id_request_calculation",
    "PutV1PayrollCompensationsIdRequestCompensationType": ".put_v1payroll_compensations_id_request_compensation_type",
    "PutV1PayrollCompensationsIdRequestRecurrence": ".put_v1payroll_compensations_id_request_recurrence",
    "PutV1PayrollCompensationsIdRequestUnit": ".put_v1payroll_compensations_id_request_unit",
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
    "PostV1PayrollCompensationsRequestCalculation",
    "PostV1PayrollCompensationsRequestCompensationType",
    "PostV1PayrollCompensationsRequestRecurrence",
    "PostV1PayrollCompensationsRequestUnit",
    "PutV1PayrollCompensationsIdRequestCalculation",
    "PutV1PayrollCompensationsIdRequestCompensationType",
    "PutV1PayrollCompensationsIdRequestRecurrence",
    "PutV1PayrollCompensationsIdRequestUnit",
]
