



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .associated_eim import AssociatedEim
    from .device_status import DeviceStatus
    from .eim_configuration import EimConfiguration
    from .eim_configuration_request import EimConfigurationRequest
    from .eim_status import EimStatus
    from .enqueue_response import EnqueueResponse
    from .error import Error
    from .initial_eim_association import InitialEimAssociation
    from .notification import Notification
    from .notification_kind import NotificationKind
    from .notifications_response import NotificationsResponse
    from .operation import Operation
    from .operation_kind import OperationKind
    from .operation_result import OperationResult
    from .operation_result_response import OperationResultResponse
    from .operation_result_status import OperationResultStatus
    from .operation_status import OperationStatus
    from .profile import Profile
_dynamic_imports: typing.Dict[str, str] = {
    "AssociatedEim": ".associated_eim",
    "DeviceStatus": ".device_status",
    "EimConfiguration": ".eim_configuration",
    "EimConfigurationRequest": ".eim_configuration_request",
    "EimStatus": ".eim_status",
    "EnqueueResponse": ".enqueue_response",
    "Error": ".error",
    "InitialEimAssociation": ".initial_eim_association",
    "Notification": ".notification",
    "NotificationKind": ".notification_kind",
    "NotificationsResponse": ".notifications_response",
    "Operation": ".operation",
    "OperationKind": ".operation_kind",
    "OperationResult": ".operation_result",
    "OperationResultResponse": ".operation_result_response",
    "OperationResultStatus": ".operation_result_status",
    "OperationStatus": ".operation_status",
    "Profile": ".profile",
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
    "AssociatedEim",
    "DeviceStatus",
    "EimConfiguration",
    "EimConfigurationRequest",
    "EimStatus",
    "EnqueueResponse",
    "Error",
    "InitialEimAssociation",
    "Notification",
    "NotificationKind",
    "NotificationsResponse",
    "Operation",
    "OperationKind",
    "OperationResult",
    "OperationResultResponse",
    "OperationResultStatus",
    "OperationStatus",
    "Profile",
]
