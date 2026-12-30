



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .types import (
        ApiResponse,
        Connection,
        ConnectionQosMetrics,
        ConnectionQosUnit,
        ConnectionScheduling,
        ConnectionStatus,
        ConnectionV2,
        ConnectionV2BackupPathType,
        ConnectionV2Endpoints,
        ConnectionV2Notifications,
        ConnectionV2Status,
        L2VpnBody,
        L2VpnServiceIdBody,
        Link,
        Location,
        Node,
        OauthScope,
        Port,
        Topology,
        User,
    )
    from .errors import BadRequestError, NotFoundError
    from . import l2vpn, link, node, topology, user
    from ._default_clients import DefaultAioHttpClient, DefaultAsyncHttpxClient
    from .client import AsyncFernApi, FernApi
    from .environment import FernApiEnvironment
    from .version import __version__
_dynamic_imports: typing.Dict[str, str] = {
    "ApiResponse": ".types",
    "AsyncFernApi": ".client",
    "BadRequestError": ".errors",
    "Connection": ".types",
    "ConnectionQosMetrics": ".types",
    "ConnectionQosUnit": ".types",
    "ConnectionScheduling": ".types",
    "ConnectionStatus": ".types",
    "ConnectionV2": ".types",
    "ConnectionV2BackupPathType": ".types",
    "ConnectionV2Endpoints": ".types",
    "ConnectionV2Notifications": ".types",
    "ConnectionV2Status": ".types",
    "DefaultAioHttpClient": "._default_clients",
    "DefaultAsyncHttpxClient": "._default_clients",
    "FernApi": ".client",
    "FernApiEnvironment": ".environment",
    "L2VpnBody": ".types",
    "L2VpnServiceIdBody": ".types",
    "Link": ".types",
    "Location": ".types",
    "Node": ".types",
    "NotFoundError": ".errors",
    "OauthScope": ".types",
    "Port": ".types",
    "Topology": ".types",
    "User": ".types",
    "__version__": ".version",
    "l2vpn": ".l2vpn",
    "link": ".link",
    "node": ".node",
    "topology": ".topology",
    "user": ".user",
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
    "ApiResponse",
    "AsyncFernApi",
    "BadRequestError",
    "Connection",
    "ConnectionQosMetrics",
    "ConnectionQosUnit",
    "ConnectionScheduling",
    "ConnectionStatus",
    "ConnectionV2",
    "ConnectionV2BackupPathType",
    "ConnectionV2Endpoints",
    "ConnectionV2Notifications",
    "ConnectionV2Status",
    "DefaultAioHttpClient",
    "DefaultAsyncHttpxClient",
    "FernApi",
    "FernApiEnvironment",
    "L2VpnBody",
    "L2VpnServiceIdBody",
    "Link",
    "Location",
    "Node",
    "NotFoundError",
    "OauthScope",
    "Port",
    "Topology",
    "User",
    "__version__",
    "l2vpn",
    "link",
    "node",
    "topology",
    "user",
]
