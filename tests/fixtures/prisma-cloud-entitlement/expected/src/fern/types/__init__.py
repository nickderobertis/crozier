



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account_group_criteria import AccountGroupCriteria
    from .account_group_metadata_view_model import AccountGroupMetadataViewModel
    from .account_group_model import AccountGroupModel
    from .account_group_page import AccountGroupPage
    from .account_group_v1 import AccountGroupV1
    from .account_group_v1page import AccountGroupV1Page
    from .account_group_view_model import AccountGroupViewModel
    from .asset_group import AssetGroup
    from .cloud_account_info import CloudAccountInfo
    from .collection import Collection
    from .custom_alert_rule import CustomAlertRule
    from .customer_support_filter import CustomerSupportFilter
    from .entity import Entity
    from .entity_type import EntityType
    from .error_details import ErrorDetails
    from .json_node import JsonNode
    from .onboard_request import OnboardRequest
    from .prisma_collection_view import PrismaCollectionView
    from .resource_list_model import ResourceListModel
    from .resource_list_names import ResourceListNames
    from .resource_list_type import ResourceListType
    from .spring_error_response import SpringErrorResponse
_dynamic_imports: typing.Dict[str, str] = {
    "AccountGroupCriteria": ".account_group_criteria",
    "AccountGroupMetadataViewModel": ".account_group_metadata_view_model",
    "AccountGroupModel": ".account_group_model",
    "AccountGroupPage": ".account_group_page",
    "AccountGroupV1": ".account_group_v1",
    "AccountGroupV1Page": ".account_group_v1page",
    "AccountGroupViewModel": ".account_group_view_model",
    "AssetGroup": ".asset_group",
    "CloudAccountInfo": ".cloud_account_info",
    "Collection": ".collection",
    "CustomAlertRule": ".custom_alert_rule",
    "CustomerSupportFilter": ".customer_support_filter",
    "Entity": ".entity",
    "EntityType": ".entity_type",
    "ErrorDetails": ".error_details",
    "JsonNode": ".json_node",
    "OnboardRequest": ".onboard_request",
    "PrismaCollectionView": ".prisma_collection_view",
    "ResourceListModel": ".resource_list_model",
    "ResourceListNames": ".resource_list_names",
    "ResourceListType": ".resource_list_type",
    "SpringErrorResponse": ".spring_error_response",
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
    "AccountGroupCriteria",
    "AccountGroupMetadataViewModel",
    "AccountGroupModel",
    "AccountGroupPage",
    "AccountGroupV1",
    "AccountGroupV1Page",
    "AccountGroupViewModel",
    "AssetGroup",
    "CloudAccountInfo",
    "Collection",
    "CustomAlertRule",
    "CustomerSupportFilter",
    "Entity",
    "EntityType",
    "ErrorDetails",
    "JsonNode",
    "OnboardRequest",
    "PrismaCollectionView",
    "ResourceListModel",
    "ResourceListNames",
    "ResourceListType",
    "SpringErrorResponse",
]
