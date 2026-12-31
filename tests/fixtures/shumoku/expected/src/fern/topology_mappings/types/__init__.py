



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_topologies_by_id_mapping_links_response import DeleteTopologiesByIdMappingLinksResponse
    from .delete_topologies_by_id_mapping_nodes_response import DeleteTopologiesByIdMappingNodesResponse
    from .get_topologies_by_id_mapping_orphans_response import GetTopologiesByIdMappingOrphansResponse
    from .get_topologies_by_id_mapping_orphans_response_orphans_item import (
        GetTopologiesByIdMappingOrphansResponseOrphansItem,
    )
    from .get_topologies_by_id_mapping_sources_response_item import GetTopologiesByIdMappingSourcesResponseItem
    from .patch_topologies_by_id_mapping_links_by_link_id_response import (
        PatchTopologiesByIdMappingLinksByLinkIdResponse,
    )
    from .patch_topologies_by_id_mapping_links_by_link_id_response_link_mapping import (
        PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping,
    )
    from .patch_topologies_by_id_mapping_nodes_by_node_id_response import (
        PatchTopologiesByIdMappingNodesByNodeIdResponse,
    )
    from .patch_topologies_by_id_mapping_nodes_by_node_id_response_node_mapping import (
        PatchTopologiesByIdMappingNodesByNodeIdResponseNodeMapping,
    )
    from .post_topologies_by_id_mapping_auto_map_links_response import PostTopologiesByIdMappingAutoMapLinksResponse
    from .put_topologies_by_id_mapping_response import PutTopologiesByIdMappingResponse
    from .put_topologies_by_id_mapping_response_skipped import PutTopologiesByIdMappingResponseSkipped
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteTopologiesByIdMappingLinksResponse": ".delete_topologies_by_id_mapping_links_response",
    "DeleteTopologiesByIdMappingNodesResponse": ".delete_topologies_by_id_mapping_nodes_response",
    "GetTopologiesByIdMappingOrphansResponse": ".get_topologies_by_id_mapping_orphans_response",
    "GetTopologiesByIdMappingOrphansResponseOrphansItem": ".get_topologies_by_id_mapping_orphans_response_orphans_item",
    "GetTopologiesByIdMappingSourcesResponseItem": ".get_topologies_by_id_mapping_sources_response_item",
    "PatchTopologiesByIdMappingLinksByLinkIdResponse": ".patch_topologies_by_id_mapping_links_by_link_id_response",
    "PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping": ".patch_topologies_by_id_mapping_links_by_link_id_response_link_mapping",
    "PatchTopologiesByIdMappingNodesByNodeIdResponse": ".patch_topologies_by_id_mapping_nodes_by_node_id_response",
    "PatchTopologiesByIdMappingNodesByNodeIdResponseNodeMapping": ".patch_topologies_by_id_mapping_nodes_by_node_id_response_node_mapping",
    "PostTopologiesByIdMappingAutoMapLinksResponse": ".post_topologies_by_id_mapping_auto_map_links_response",
    "PutTopologiesByIdMappingResponse": ".put_topologies_by_id_mapping_response",
    "PutTopologiesByIdMappingResponseSkipped": ".put_topologies_by_id_mapping_response_skipped",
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
    "DeleteTopologiesByIdMappingLinksResponse",
    "DeleteTopologiesByIdMappingNodesResponse",
    "GetTopologiesByIdMappingOrphansResponse",
    "GetTopologiesByIdMappingOrphansResponseOrphansItem",
    "GetTopologiesByIdMappingSourcesResponseItem",
    "PatchTopologiesByIdMappingLinksByLinkIdResponse",
    "PatchTopologiesByIdMappingLinksByLinkIdResponseLinkMapping",
    "PatchTopologiesByIdMappingNodesByNodeIdResponse",
    "PatchTopologiesByIdMappingNodesByNodeIdResponseNodeMapping",
    "PostTopologiesByIdMappingAutoMapLinksResponse",
    "PutTopologiesByIdMappingResponse",
    "PutTopologiesByIdMappingResponseSkipped",
]
