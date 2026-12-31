



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .resources import Resources
    from .address import Address
    from .attributes import Attributes
    from .cat import Cat
    from .cat_skill import CatSkill
    from .check_permissions_request_value import CheckPermissionsRequestValue
    from .cover_url import CoverUrl
    from .create_quote_request_kind import CreateQuoteRequestKind
    from .deployment import Deployment
    from .describe_volume_request import DescribeVolumeRequest
    from .dog import Dog
    from .flag_snapshot import FlagSnapshot
    from .flag_snapshot_value import FlagSnapshotValue
    from .item_id import ItemId
    from .item_ids import ItemIds
    from .level import Level
    from .merge_branch_operation_type import MergeBranchOperationType
    from .pet import Pet, Pet_Cat, Pet_Dog
    from .priority import Priority
    from .put_flag_overrides_request_value import PutFlagOverridesRequestValue
    from .raise_volume_request import RaiseVolumeRequest
    from .refresh_request import RefreshRequest
    from .report_lines import ReportLines
    from .resource import Resource
    from .set_mute_request import SetMuteRequest
    from .set_status_request_body import SetStatusRequestBody
    from .set_volume_request import SetVolumeRequest
    from .try_mute_request import TryMuteRequest
    from .unit import Unit
    from .update_pet_request import UpdatePetRequest, UpdatePetRequest_Cat, UpdatePetRequest_Dog
    from .workload import Workload, Workload_Service, Workload_Wasm
    from .workload_service import WorkloadService
    from .workload_wasm import WorkloadWasm
_dynamic_imports: typing.Dict[str, str] = {
    "Address": ".address",
    "Attributes": ".attributes",
    "Cat": ".cat",
    "CatSkill": ".cat_skill",
    "CheckPermissionsRequestValue": ".check_permissions_request_value",
    "CoverUrl": ".cover_url",
    "CreateQuoteRequestKind": ".create_quote_request_kind",
    "Deployment": ".deployment",
    "DescribeVolumeRequest": ".describe_volume_request",
    "Dog": ".dog",
    "FlagSnapshot": ".flag_snapshot",
    "FlagSnapshotValue": ".flag_snapshot_value",
    "ItemId": ".item_id",
    "ItemIds": ".item_ids",
    "Level": ".level",
    "MergeBranchOperationType": ".merge_branch_operation_type",
    "Pet": ".pet",
    "Pet_Cat": ".pet",
    "Pet_Dog": ".pet",
    "Priority": ".priority",
    "PutFlagOverridesRequestValue": ".put_flag_overrides_request_value",
    "RaiseVolumeRequest": ".raise_volume_request",
    "RefreshRequest": ".refresh_request",
    "ReportLines": ".report_lines",
    "Resource": ".resource",
    "Resources": ".resources",
    "SetMuteRequest": ".set_mute_request",
    "SetStatusRequestBody": ".set_status_request_body",
    "SetVolumeRequest": ".set_volume_request",
    "TryMuteRequest": ".try_mute_request",
    "Unit": ".unit",
    "UpdatePetRequest": ".update_pet_request",
    "UpdatePetRequest_Cat": ".update_pet_request",
    "UpdatePetRequest_Dog": ".update_pet_request",
    "Workload": ".workload",
    "WorkloadService": ".workload_service",
    "WorkloadWasm": ".workload_wasm",
    "Workload_Service": ".workload",
    "Workload_Wasm": ".workload",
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
    "Address",
    "Attributes",
    "Cat",
    "CatSkill",
    "CheckPermissionsRequestValue",
    "CoverUrl",
    "CreateQuoteRequestKind",
    "Deployment",
    "DescribeVolumeRequest",
    "Dog",
    "FlagSnapshot",
    "FlagSnapshotValue",
    "ItemId",
    "ItemIds",
    "Level",
    "MergeBranchOperationType",
    "Pet",
    "Pet_Cat",
    "Pet_Dog",
    "Priority",
    "PutFlagOverridesRequestValue",
    "RaiseVolumeRequest",
    "RefreshRequest",
    "ReportLines",
    "Resource",
    "Resources",
    "SetMuteRequest",
    "SetStatusRequestBody",
    "SetVolumeRequest",
    "TryMuteRequest",
    "Unit",
    "UpdatePetRequest",
    "UpdatePetRequest_Cat",
    "UpdatePetRequest_Dog",
    "Workload",
    "WorkloadService",
    "WorkloadWasm",
    "Workload_Service",
    "Workload_Wasm",
]
