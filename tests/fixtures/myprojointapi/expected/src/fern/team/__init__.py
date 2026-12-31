



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem, ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse
_dynamic_imports: typing.Dict[str, str] = {
    "B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem": ".types",
    "ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse": ".types",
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


__all__ = ["B405C2C63Fd485E0477Aadfc337Dd817RequestMembersItem", "ZeroD2939606198F4Ab1F0517Db47Ba0EceResponse"]
