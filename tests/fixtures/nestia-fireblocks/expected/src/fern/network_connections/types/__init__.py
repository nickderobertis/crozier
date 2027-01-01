



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .delete_network_connections_connection_id_response import DeleteNetworkConnectionsConnectionIdResponse
    from .delete_network_ids_network_id_response import DeleteNetworkIdsNetworkIdResponse
    from .get_network_connections_connection_id_is_third_party_routing_asset_type_request_asset_type import (
        GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType,
    )
    from .get_network_connections_connection_id_is_third_party_routing_asset_type_response import (
        GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse,
    )
    from .patch_network_connections_connection_id_set_routing_policy_response import (
        PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse,
    )
    from .patch_network_ids_network_id_set_discoverability_response import (
        PatchNetworkIdsNetworkIdSetDiscoverabilityResponse,
    )
    from .patch_network_ids_network_id_set_name_response import PatchNetworkIdsNetworkIdSetNameResponse
    from .patch_network_ids_network_id_set_routing_policy_response import (
        PatchNetworkIdsNetworkIdSetRoutingPolicyResponse,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "DeleteNetworkConnectionsConnectionIdResponse": ".delete_network_connections_connection_id_response",
    "DeleteNetworkIdsNetworkIdResponse": ".delete_network_ids_network_id_response",
    "GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType": ".get_network_connections_connection_id_is_third_party_routing_asset_type_request_asset_type",
    "GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse": ".get_network_connections_connection_id_is_third_party_routing_asset_type_response",
    "PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse": ".patch_network_connections_connection_id_set_routing_policy_response",
    "PatchNetworkIdsNetworkIdSetDiscoverabilityResponse": ".patch_network_ids_network_id_set_discoverability_response",
    "PatchNetworkIdsNetworkIdSetNameResponse": ".patch_network_ids_network_id_set_name_response",
    "PatchNetworkIdsNetworkIdSetRoutingPolicyResponse": ".patch_network_ids_network_id_set_routing_policy_response",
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
    "DeleteNetworkConnectionsConnectionIdResponse",
    "DeleteNetworkIdsNetworkIdResponse",
    "GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeRequestAssetType",
    "GetNetworkConnectionsConnectionIdIsThirdPartyRoutingAssetTypeResponse",
    "PatchNetworkConnectionsConnectionIdSetRoutingPolicyResponse",
    "PatchNetworkIdsNetworkIdSetDiscoverabilityResponse",
    "PatchNetworkIdsNetworkIdSetNameResponse",
    "PatchNetworkIdsNetworkIdSetRoutingPolicyResponse",
]
