



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        AssociatedEim,
        DeviceStatus,
        EimConfiguration,
        EimConfigurationRequest,
        EimStatus,
        EnqueueResponse,
        Error,
        InitialEimAssociation,
        Notification,
        NotificationKind,
        NotificationsResponse,
        Operation,
        OperationKind,
        OperationResult,
        OperationResultResponse,
        OperationResultStatus,
        OperationStatus,
        Profile,
    )
    from .errors import BadRequestError, InternalServerError, NotFoundError, ServiceUnavailableError
    from . import devices, operations
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "AssociatedEim": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "DeviceStatus": ".types",
    "EimConfiguration": ".types",
    "EimConfigurationRequest": ".types",
    "EimStatus": ".types",
    "EnqueueResponse": ".types",
    "Error": ".types",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "InitialEimAssociation": ".types",
    "InternalServerError": ".errors",
    "NotFoundError": ".errors",
    "Notification": ".types",
    "NotificationKind": ".types",
    "NotificationsResponse": ".types",
    "Operation": ".types",
    "OperationKind": ".types",
    "OperationResult": ".types",
    "OperationResultResponse": ".types",
    "OperationResultStatus": ".types",
    "OperationStatus": ".types",
    "Profile": ".types",
    "ServiceUnavailableError": ".errors",
    "__version__": ".version",
    "devices": ".devices",
    "operations": ".operations",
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
    "AsyncFernApi",
    "BadRequestError",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "DeviceStatus",
    "EimConfiguration",
    "EimConfigurationRequest",
    "EimStatus",
    "EnqueueResponse",
    "Error",
    "FernApi",
    "FernApiEnvironment",
    "InitialEimAssociation",
    "InternalServerError",
    "NotFoundError",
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
    "ServiceUnavailableError",
    "__version__",
    "devices",
    "operations",
]
