



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .copy_mission_request_default_role import CopyMissionRequestDefaultRole
    from .create_mission_allow_dupe_request_default_role import CreateMissionAllowDupeRequestDefaultRole
    from .create_mission_layer_by_guid_request_type import CreateMissionLayerByGuidRequestType
    from .create_mission_layer_request_type import CreateMissionLayerRequestType
    from .create_mission_request_default_role import CreateMissionRequestDefaultRole
    from .invite_to_mission_by_guid_request_role import InviteToMissionByGuidRequestRole
    from .invite_to_mission_by_guid_request_type import InviteToMissionByGuidRequestType
    from .invite_to_mission_request_role import InviteToMissionRequestRole
    from .invite_to_mission_request_type import InviteToMissionRequestType
    from .set_mission_role_by_guid_request_role import SetMissionRoleByGuidRequestRole
    from .set_mission_role_request_role import SetMissionRoleRequestRole
    from .uninvite_from_mission_by_guid_request_type import UninviteFromMissionByGuidRequestType
    from .uninvite_from_mission_request_type import UninviteFromMissionRequestType
_dynamic_imports: typing.Dict[str, str] = {
    "CopyMissionRequestDefaultRole": ".copy_mission_request_default_role",
    "CreateMissionAllowDupeRequestDefaultRole": ".create_mission_allow_dupe_request_default_role",
    "CreateMissionLayerByGuidRequestType": ".create_mission_layer_by_guid_request_type",
    "CreateMissionLayerRequestType": ".create_mission_layer_request_type",
    "CreateMissionRequestDefaultRole": ".create_mission_request_default_role",
    "InviteToMissionByGuidRequestRole": ".invite_to_mission_by_guid_request_role",
    "InviteToMissionByGuidRequestType": ".invite_to_mission_by_guid_request_type",
    "InviteToMissionRequestRole": ".invite_to_mission_request_role",
    "InviteToMissionRequestType": ".invite_to_mission_request_type",
    "SetMissionRoleByGuidRequestRole": ".set_mission_role_by_guid_request_role",
    "SetMissionRoleRequestRole": ".set_mission_role_request_role",
    "UninviteFromMissionByGuidRequestType": ".uninvite_from_mission_by_guid_request_type",
    "UninviteFromMissionRequestType": ".uninvite_from_mission_request_type",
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
    "CopyMissionRequestDefaultRole",
    "CreateMissionAllowDupeRequestDefaultRole",
    "CreateMissionLayerByGuidRequestType",
    "CreateMissionLayerRequestType",
    "CreateMissionRequestDefaultRole",
    "InviteToMissionByGuidRequestRole",
    "InviteToMissionByGuidRequestType",
    "InviteToMissionRequestRole",
    "InviteToMissionRequestType",
    "SetMissionRoleByGuidRequestRole",
    "SetMissionRoleRequestRole",
    "UninviteFromMissionByGuidRequestType",
    "UninviteFromMissionRequestType",
]
