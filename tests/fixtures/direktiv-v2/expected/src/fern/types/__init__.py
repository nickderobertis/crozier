



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .file_node_without_data import FileNodeWithoutData
    from .file_node_without_data_type import FileNodeWithoutDataType
    from .route import Route
    from .route_spec import RouteSpec
    from .route_spec_x_direktiv_config import RouteSpecXDirektivConfig
    from .route_spec_x_direktiv_config_plugins import RouteSpecXDirektivConfigPlugins
    from .route_spec_x_direktiv_config_plugins_auth_item import RouteSpecXDirektivConfigPluginsAuthItem
    from .route_spec_x_direktiv_config_plugins_inbound_item import RouteSpecXDirektivConfigPluginsInboundItem
    from .route_spec_x_direktiv_config_plugins_outbound_item import RouteSpecXDirektivConfigPluginsOutboundItem
    from .route_spec_x_direktiv_config_plugins_target import RouteSpecXDirektivConfigPluginsTarget
_dynamic_imports: typing.Dict[str, str] = {
    "FileNodeWithoutData": ".file_node_without_data",
    "FileNodeWithoutDataType": ".file_node_without_data_type",
    "Route": ".route",
    "RouteSpec": ".route_spec",
    "RouteSpecXDirektivConfig": ".route_spec_x_direktiv_config",
    "RouteSpecXDirektivConfigPlugins": ".route_spec_x_direktiv_config_plugins",
    "RouteSpecXDirektivConfigPluginsAuthItem": ".route_spec_x_direktiv_config_plugins_auth_item",
    "RouteSpecXDirektivConfigPluginsInboundItem": ".route_spec_x_direktiv_config_plugins_inbound_item",
    "RouteSpecXDirektivConfigPluginsOutboundItem": ".route_spec_x_direktiv_config_plugins_outbound_item",
    "RouteSpecXDirektivConfigPluginsTarget": ".route_spec_x_direktiv_config_plugins_target",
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
    "FileNodeWithoutData",
    "FileNodeWithoutDataType",
    "Route",
    "RouteSpec",
    "RouteSpecXDirektivConfig",
    "RouteSpecXDirektivConfigPlugins",
    "RouteSpecXDirektivConfigPluginsAuthItem",
    "RouteSpecXDirektivConfigPluginsInboundItem",
    "RouteSpecXDirektivConfigPluginsOutboundItem",
    "RouteSpecXDirektivConfigPluginsTarget",
]
