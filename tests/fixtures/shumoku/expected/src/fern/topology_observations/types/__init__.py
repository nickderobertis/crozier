



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_topologies_by_id_observations_response_item import GetTopologiesByIdObservationsResponseItem
    from .get_topologies_by_id_observations_response_item_status import GetTopologiesByIdObservationsResponseItemStatus
    from .post_topologies_by_topology_id_sources_by_source_id_observation_request_status import (
        PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus,
    )
    from .post_topologies_by_topology_id_sources_by_source_id_observation_response import (
        PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetTopologiesByIdObservationsResponseItem": ".get_topologies_by_id_observations_response_item",
    "GetTopologiesByIdObservationsResponseItemStatus": ".get_topologies_by_id_observations_response_item_status",
    "PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus": ".post_topologies_by_topology_id_sources_by_source_id_observation_request_status",
    "PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse": ".post_topologies_by_topology_id_sources_by_source_id_observation_response",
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
    "GetTopologiesByIdObservationsResponseItem",
    "GetTopologiesByIdObservationsResponseItemStatus",
    "PostTopologiesByTopologyIdSourcesBySourceIdObservationRequestStatus",
    "PostTopologiesByTopologyIdSourcesBySourceIdObservationResponse",
]
