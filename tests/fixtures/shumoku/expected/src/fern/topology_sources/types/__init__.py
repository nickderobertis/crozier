



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .post_topologies_by_topology_id_sources_by_source_id_clear_response import (
        PostTopologiesByTopologyIdSourcesBySourceIdClearResponse,
    )
    from .post_topologies_by_topology_id_sources_by_source_id_probe_response import (
        PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse,
    )
    from .post_topologies_by_topology_id_sources_response import PostTopologiesByTopologyIdSourcesResponse
    from .post_topologies_by_topology_id_sources_response_data_source_id import (
        PostTopologiesByTopologyIdSourcesResponseDataSourceId,
    )
    from .put_topologies_by_topology_id_sources_request_sources_item import (
        PutTopologiesByTopologyIdSourcesRequestSourcesItem,
    )
    from .put_topologies_by_topology_id_sources_request_sources_item_link_contribution import (
        PutTopologiesByTopologyIdSourcesRequestSourcesItemLinkContribution,
    )
    from .put_topologies_by_topology_id_sources_request_sources_item_node_contribution import (
        PutTopologiesByTopologyIdSourcesRequestSourcesItemNodeContribution,
    )
    from .put_topologies_by_topology_id_sources_request_sources_item_purpose import (
        PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose,
    )
    from .put_topologies_by_topology_id_sources_request_sources_item_sync_mode import (
        PutTopologiesByTopologyIdSourcesRequestSourcesItemSyncMode,
    )
    from .update_topology_source_link_contribution import UpdateTopologySourceLinkContribution
    from .update_topology_source_node_contribution import UpdateTopologySourceNodeContribution
    from .update_topology_source_sync_mode import UpdateTopologySourceSyncMode
_dynamic_imports: typing.Dict[str, str] = {
    "PostTopologiesByTopologyIdSourcesBySourceIdClearResponse": ".post_topologies_by_topology_id_sources_by_source_id_clear_response",
    "PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse": ".post_topologies_by_topology_id_sources_by_source_id_probe_response",
    "PostTopologiesByTopologyIdSourcesResponse": ".post_topologies_by_topology_id_sources_response",
    "PostTopologiesByTopologyIdSourcesResponseDataSourceId": ".post_topologies_by_topology_id_sources_response_data_source_id",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItem": ".put_topologies_by_topology_id_sources_request_sources_item",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemLinkContribution": ".put_topologies_by_topology_id_sources_request_sources_item_link_contribution",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemNodeContribution": ".put_topologies_by_topology_id_sources_request_sources_item_node_contribution",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose": ".put_topologies_by_topology_id_sources_request_sources_item_purpose",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemSyncMode": ".put_topologies_by_topology_id_sources_request_sources_item_sync_mode",
    "UpdateTopologySourceLinkContribution": ".update_topology_source_link_contribution",
    "UpdateTopologySourceNodeContribution": ".update_topology_source_node_contribution",
    "UpdateTopologySourceSyncMode": ".update_topology_source_sync_mode",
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
    "PostTopologiesByTopologyIdSourcesBySourceIdClearResponse",
    "PostTopologiesByTopologyIdSourcesBySourceIdProbeResponse",
    "PostTopologiesByTopologyIdSourcesResponse",
    "PostTopologiesByTopologyIdSourcesResponseDataSourceId",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItem",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemLinkContribution",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemNodeContribution",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemPurpose",
    "PutTopologiesByTopologyIdSourcesRequestSourcesItemSyncMode",
    "UpdateTopologySourceLinkContribution",
    "UpdateTopologySourceNodeContribution",
    "UpdateTopologySourceSyncMode",
]
