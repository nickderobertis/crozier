



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_topologies_by_id_export_request_format import GetTopologiesByIdExportRequestFormat
    from .put_topologies_by_id_composition_request_composition_mode import (
        PutTopologiesByIdCompositionRequestCompositionMode,
    )
    from .put_topologies_by_id_composition_request_scope import PutTopologiesByIdCompositionRequestScope
    from .put_topologies_by_id_composition_request_scope_exclude_item import (
        PutTopologiesByIdCompositionRequestScopeExcludeItem,
    )
    from .put_topologies_by_id_composition_request_scope_exclude_item_attr import (
        PutTopologiesByIdCompositionRequestScopeExcludeItemAttr,
    )
    from .put_topologies_by_id_composition_request_scope_include_item import (
        PutTopologiesByIdCompositionRequestScopeIncludeItem,
    )
    from .put_topologies_by_id_composition_request_scope_include_item_attr import (
        PutTopologiesByIdCompositionRequestScopeIncludeItemAttr,
    )
    from .put_topologies_by_id_composition_request_scope_mode import PutTopologiesByIdCompositionRequestScopeMode
    from .update_topology_display_settings_edge_style import UpdateTopologyDisplaySettingsEdgeStyle
    from .update_topology_display_settings_spline_mode import UpdateTopologyDisplaySettingsSplineMode
_dynamic_imports: typing.Dict[str, str] = {
    "GetTopologiesByIdExportRequestFormat": ".get_topologies_by_id_export_request_format",
    "PutTopologiesByIdCompositionRequestCompositionMode": ".put_topologies_by_id_composition_request_composition_mode",
    "PutTopologiesByIdCompositionRequestScope": ".put_topologies_by_id_composition_request_scope",
    "PutTopologiesByIdCompositionRequestScopeExcludeItem": ".put_topologies_by_id_composition_request_scope_exclude_item",
    "PutTopologiesByIdCompositionRequestScopeExcludeItemAttr": ".put_topologies_by_id_composition_request_scope_exclude_item_attr",
    "PutTopologiesByIdCompositionRequestScopeIncludeItem": ".put_topologies_by_id_composition_request_scope_include_item",
    "PutTopologiesByIdCompositionRequestScopeIncludeItemAttr": ".put_topologies_by_id_composition_request_scope_include_item_attr",
    "PutTopologiesByIdCompositionRequestScopeMode": ".put_topologies_by_id_composition_request_scope_mode",
    "UpdateTopologyDisplaySettingsEdgeStyle": ".update_topology_display_settings_edge_style",
    "UpdateTopologyDisplaySettingsSplineMode": ".update_topology_display_settings_spline_mode",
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
    "GetTopologiesByIdExportRequestFormat",
    "PutTopologiesByIdCompositionRequestCompositionMode",
    "PutTopologiesByIdCompositionRequestScope",
    "PutTopologiesByIdCompositionRequestScopeExcludeItem",
    "PutTopologiesByIdCompositionRequestScopeExcludeItemAttr",
    "PutTopologiesByIdCompositionRequestScopeIncludeItem",
    "PutTopologiesByIdCompositionRequestScopeIncludeItemAttr",
    "PutTopologiesByIdCompositionRequestScopeMode",
    "UpdateTopologyDisplaySettingsEdgeStyle",
    "UpdateTopologyDisplaySettingsSplineMode",
]
