



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_response import ApiResponse
    from .connection import Connection
    from .connection_qos_metrics import ConnectionQosMetrics
    from .connection_qos_unit import ConnectionQosUnit
    from .connection_scheduling import ConnectionScheduling
    from .connection_status import ConnectionStatus
    from .connection_v2 import ConnectionV2
    from .connection_v2backup_path_type import ConnectionV2BackupPathType
    from .connection_v2endpoints import ConnectionV2Endpoints
    from .connection_v2notifications import ConnectionV2Notifications
    from .connection_v2status import ConnectionV2Status
    from .l2vpn_body import L2VpnBody
    from .l2vpn_service_id_body import L2VpnServiceIdBody
    from .link import Link
    from .location import Location
    from .node import Node
    from .oauth_scope import OauthScope
    from .port import Port
    from .topology import Topology
    from .user import User
_dynamic_imports: typing.Dict[str, str] = {
    "ApiResponse": ".api_response",
    "Connection": ".connection",
    "ConnectionQosMetrics": ".connection_qos_metrics",
    "ConnectionQosUnit": ".connection_qos_unit",
    "ConnectionScheduling": ".connection_scheduling",
    "ConnectionStatus": ".connection_status",
    "ConnectionV2": ".connection_v2",
    "ConnectionV2BackupPathType": ".connection_v2backup_path_type",
    "ConnectionV2Endpoints": ".connection_v2endpoints",
    "ConnectionV2Notifications": ".connection_v2notifications",
    "ConnectionV2Status": ".connection_v2status",
    "L2VpnBody": ".l2vpn_body",
    "L2VpnServiceIdBody": ".l2vpn_service_id_body",
    "Link": ".link",
    "Location": ".location",
    "Node": ".node",
    "OauthScope": ".oauth_scope",
    "Port": ".port",
    "Topology": ".topology",
    "User": ".user",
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
    "L2VpnBody",
    "L2VpnServiceIdBody",
    "Link",
    "Location",
    "Node",
    "OauthScope",
    "Port",
    "Topology",
    "User",
]
