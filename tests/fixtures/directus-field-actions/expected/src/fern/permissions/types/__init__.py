



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .create_permission_request_comment import CreatePermissionRequestComment
    from .create_permission_request_create import CreatePermissionRequestCreate
    from .create_permission_request_delete import CreatePermissionRequestDelete
    from .create_permission_request_explain import CreatePermissionRequestExplain
    from .create_permission_request_read import CreatePermissionRequestRead
    from .create_permission_request_update import CreatePermissionRequestUpdate
    from .create_permission_response import CreatePermissionResponse
    from .get_my_permissions_response import GetMyPermissionsResponse
    from .get_permission_response import GetPermissionResponse
    from .get_permissions_response import GetPermissionsResponse
    from .update_permission_request_comment import UpdatePermissionRequestComment
    from .update_permission_request_create import UpdatePermissionRequestCreate
    from .update_permission_request_delete import UpdatePermissionRequestDelete
    from .update_permission_request_explain import UpdatePermissionRequestExplain
    from .update_permission_request_read import UpdatePermissionRequestRead
    from .update_permission_request_update import UpdatePermissionRequestUpdate
    from .update_permission_response import UpdatePermissionResponse
    from .update_permissions_request_data import UpdatePermissionsRequestData
    from .update_permissions_request_data_comment import UpdatePermissionsRequestDataComment
    from .update_permissions_request_data_create import UpdatePermissionsRequestDataCreate
    from .update_permissions_request_data_delete import UpdatePermissionsRequestDataDelete
    from .update_permissions_request_data_explain import UpdatePermissionsRequestDataExplain
    from .update_permissions_request_data_read import UpdatePermissionsRequestDataRead
    from .update_permissions_request_data_update import UpdatePermissionsRequestDataUpdate
    from .update_permissions_response import UpdatePermissionsResponse
_dynamic_imports: typing.Dict[str, str] = {
    "CreatePermissionRequestComment": ".create_permission_request_comment",
    "CreatePermissionRequestCreate": ".create_permission_request_create",
    "CreatePermissionRequestDelete": ".create_permission_request_delete",
    "CreatePermissionRequestExplain": ".create_permission_request_explain",
    "CreatePermissionRequestRead": ".create_permission_request_read",
    "CreatePermissionRequestUpdate": ".create_permission_request_update",
    "CreatePermissionResponse": ".create_permission_response",
    "GetMyPermissionsResponse": ".get_my_permissions_response",
    "GetPermissionResponse": ".get_permission_response",
    "GetPermissionsResponse": ".get_permissions_response",
    "UpdatePermissionRequestComment": ".update_permission_request_comment",
    "UpdatePermissionRequestCreate": ".update_permission_request_create",
    "UpdatePermissionRequestDelete": ".update_permission_request_delete",
    "UpdatePermissionRequestExplain": ".update_permission_request_explain",
    "UpdatePermissionRequestRead": ".update_permission_request_read",
    "UpdatePermissionRequestUpdate": ".update_permission_request_update",
    "UpdatePermissionResponse": ".update_permission_response",
    "UpdatePermissionsRequestData": ".update_permissions_request_data",
    "UpdatePermissionsRequestDataComment": ".update_permissions_request_data_comment",
    "UpdatePermissionsRequestDataCreate": ".update_permissions_request_data_create",
    "UpdatePermissionsRequestDataDelete": ".update_permissions_request_data_delete",
    "UpdatePermissionsRequestDataExplain": ".update_permissions_request_data_explain",
    "UpdatePermissionsRequestDataRead": ".update_permissions_request_data_read",
    "UpdatePermissionsRequestDataUpdate": ".update_permissions_request_data_update",
    "UpdatePermissionsResponse": ".update_permissions_response",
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
