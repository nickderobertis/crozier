



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        PostV1PayrollCompensationsRequestCalculation,
        PostV1PayrollCompensationsRequestCompensationType,
        PostV1PayrollCompensationsRequestRecurrence,
        PostV1PayrollCompensationsRequestUnit,
        PutV1PayrollCompensationsIdRequestCalculation,
        PutV1PayrollCompensationsIdRequestCompensationType,
        PutV1PayrollCompensationsIdRequestRecurrence,
        PutV1PayrollCompensationsIdRequestUnit,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "PostV1PayrollCompensationsRequestCalculation": ".types",
    "PostV1PayrollCompensationsRequestCompensationType": ".types",
    "PostV1PayrollCompensationsRequestRecurrence": ".types",
    "PostV1PayrollCompensationsRequestUnit": ".types",
    "PutV1PayrollCompensationsIdRequestCalculation": ".types",
    "PutV1PayrollCompensationsIdRequestCompensationType": ".types",
    "PutV1PayrollCompensationsIdRequestRecurrence": ".types",
    "PutV1PayrollCompensationsIdRequestUnit": ".types",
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
