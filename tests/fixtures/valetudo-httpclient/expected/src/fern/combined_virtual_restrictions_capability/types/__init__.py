



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pa import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPa,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pb import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPb,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pc import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPc,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pd import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPd,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_type import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItem,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPoints,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pa import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPa,
    )
    from .get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pb import (
        GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPb,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pa import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pb import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pc import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pd import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_type import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pa import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa,
    )
    from .put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pb import (
        PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPa": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pa",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPb": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pb",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPc": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pc",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPd": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_points_pd",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_restricted_zones_item_type",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItem": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPoints": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPa": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pa",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPb": ".get_api_v2robot_capabilities_combined_virtual_restrictions_capability_response_virtual_walls_item_points_pb",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pa",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pb",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pc",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_points_pd",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_restricted_zones_item_type",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pa",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb": ".put_api_v2robot_capabilities_combined_virtual_restrictions_capability_request_virtual_walls_item_points_pb",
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
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponse",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItem",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPoints",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPa",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPb",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPc",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemPointsPd",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseRestrictedZonesItemType",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItem",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPoints",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPa",
    "GetApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityResponseVirtualWallsItemPointsPb",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItem",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPoints",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPa",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPb",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPc",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemPointsPd",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestRestrictedZonesItemType",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItem",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPoints",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPa",
    "PutApiV2RobotCapabilitiesCombinedVirtualRestrictionsCapabilityRequestVirtualWallsItemPointsPb",
]
