



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        CreatePermissionRequestComment,
        CreatePermissionRequestCreate,
        CreatePermissionRequestDelete,
        CreatePermissionRequestExplain,
        CreatePermissionRequestRead,
        CreatePermissionRequestUpdate,
        CreatePermissionResponse,
        GetMyPermissionsResponse,
        GetPermissionResponse,
        GetPermissionsResponse,
        UpdatePermissionRequestComment,
        UpdatePermissionRequestCreate,
        UpdatePermissionRequestDelete,
        UpdatePermissionRequestExplain,
        UpdatePermissionRequestRead,
        UpdatePermissionRequestUpdate,
        UpdatePermissionResponse,
        UpdatePermissionsRequestData,
        UpdatePermissionsRequestDataComment,
        UpdatePermissionsRequestDataCreate,
        UpdatePermissionsRequestDataDelete,
        UpdatePermissionsRequestDataExplain,
        UpdatePermissionsRequestDataRead,
        UpdatePermissionsRequestDataUpdate,
        UpdatePermissionsResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "CreatePermissionRequestComment": ".types",
    "CreatePermissionRequestCreate": ".types",
    "CreatePermissionRequestDelete": ".types",
    "CreatePermissionRequestExplain": ".types",
    "CreatePermissionRequestRead": ".types",
    "CreatePermissionRequestUpdate": ".types",
    "CreatePermissionResponse": ".types",
    "GetMyPermissionsResponse": ".types",
    "GetPermissionResponse": ".types",
    "GetPermissionsResponse": ".types",
    "UpdatePermissionRequestComment": ".types",
    "UpdatePermissionRequestCreate": ".types",
    "UpdatePermissionRequestDelete": ".types",
    "UpdatePermissionRequestExplain": ".types",
    "UpdatePermissionRequestRead": ".types",
    "UpdatePermissionRequestUpdate": ".types",
    "UpdatePermissionResponse": ".types",
    "UpdatePermissionsRequestData": ".types",
    "UpdatePermissionsRequestDataComment": ".types",
    "UpdatePermissionsRequestDataCreate": ".types",
    "UpdatePermissionsRequestDataDelete": ".types",
    "UpdatePermissionsRequestDataExplain": ".types",
    "UpdatePermissionsRequestDataRead": ".types",
    "UpdatePermissionsRequestDataUpdate": ".types",
    "UpdatePermissionsResponse": ".types",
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
    "CreatePermissionRequestComment",
    "CreatePermissionRequestCreate",
    "CreatePermissionRequestDelete",
    "CreatePermissionRequestExplain",
    "CreatePermissionRequestRead",
    "CreatePermissionRequestUpdate",
    "CreatePermissionResponse",
    "GetMyPermissionsResponse",
    "GetPermissionResponse",
    "GetPermissionsResponse",
    "UpdatePermissionRequestComment",
    "UpdatePermissionRequestCreate",
    "UpdatePermissionRequestDelete",
    "UpdatePermissionRequestExplain",
    "UpdatePermissionRequestRead",
    "UpdatePermissionRequestUpdate",
    "UpdatePermissionResponse",
    "UpdatePermissionsRequestData",
    "UpdatePermissionsRequestDataComment",
    "UpdatePermissionsRequestDataCreate",
    "UpdatePermissionsRequestDataDelete",
    "UpdatePermissionsRequestDataExplain",
    "UpdatePermissionsRequestDataRead",
    "UpdatePermissionsRequestDataUpdate",
    "UpdatePermissionsResponse",
]
