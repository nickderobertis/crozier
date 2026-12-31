



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .resources_read_api_list_targets_response_item import ResourcesReadApiListTargetsResponseItem
    from .resources_read_api_list_targets_response_item_active_status import (
        ResourcesReadApiListTargetsResponseItemActiveStatus,
    )
    from .resources_read_api_list_sources_response_item import ResourcesReadApiListSourcesResponseItem
    from .resources_read_api_list_sources_response_item_active_status import (
        ResourcesReadApiListSourcesResponseItemActiveStatus,
    )
    from .resources_read_api_list_resources_by_types_response_item import (
        ResourcesReadApiListResourcesByTypesResponseItem,
    )
    from .resources_read_api_list_resources_by_types_response_item_active_status import (
        ResourcesReadApiListResourcesByTypesResponseItemActiveStatus,
    )
    from .resources_read_api_list_resources_response_item import ResourcesReadApiListResourcesResponseItem
    from .resources_read_api_list_resources_response_item_active_status import (
        ResourcesReadApiListResourcesResponseItemActiveStatus,
    )
    from .resources_read_api_list_types_response_item import ResourcesReadApiListTypesResponseItem
    from .resources_read_api_graph_targets_response_item import ResourcesReadApiGraphTargetsResponseItem
    from .resources_read_api_graph_targets_response_item_active_status import (
        ResourcesReadApiGraphTargetsResponseItemActiveStatus,
    )
    from .resources_read_api_graph_sources_response_item import ResourcesReadApiGraphSourcesResponseItem
    from .resources_read_api_graph_sources_response_item_active_status import (
        ResourcesReadApiGraphSourcesResponseItemActiveStatus,
    )
    from .resources_read_api_graph_resources_response_item import ResourcesReadApiGraphResourcesResponseItem
    from .resources_read_api_graph_resources_response_item_active_status import (
        ResourcesReadApiGraphResourcesResponseItemActiveStatus,
    )
    from .resources_read_api_list_dataspaces_response_item import ResourcesReadApiListDataspacesResponseItem
    from .data_array_read_api_get_array_meta_data_response import DataArrayReadApiGetArrayMetaDataResponse
    from .data_array_read_api_get_array_meta_data_response_array_type import (
        DataArrayReadApiGetArrayMetaDataResponseArrayType,
    )
    from .data_array_read_api_get_array_meta_data_response_uid import DataArrayReadApiGetArrayMetaDataResponseUid
    from .data_array_read_api_get_array_request_format import DataArrayReadApiGetArrayRequestFormat
    from .data_array_read_api_get_array_response import DataArrayReadApiGetArrayResponse
    from .data_array_read_api_get_array_response_data import DataArrayReadApiGetArrayResponseData
    from .data_array_read_api_get_array_response_uid import DataArrayReadApiGetArrayResponseUid
    from .data_array_read_api_get_object_arrays_response_item import DataArrayReadApiGetObjectArraysResponseItem
    from .data_array_read_api_get_object_arrays_response_item_array_type import (
        DataArrayReadApiGetObjectArraysResponseItemArrayType,
    )
    from .data_array_read_api_get_object_arrays_response_item_uid import DataArrayReadApiGetObjectArraysResponseItemUid
    from .objects_read_api_get_data_object_request_format import ObjectsReadApiGetDataObjectRequestFormat
    from .objects_read_api_get_data_object_response_item import ObjectsReadApiGetDataObjectResponseItem
    from .objects_read_api_get_data_object_response_item_citation import ObjectsReadApiGetDataObjectResponseItemCitation
_dynamic_imports: typing.Dict[str, str] = {
    "DataArrayReadApiGetArrayMetaDataResponse": ".data_array_read_api_get_array_meta_data_response",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType": ".data_array_read_api_get_array_meta_data_response_array_type",
    "DataArrayReadApiGetArrayMetaDataResponseUid": ".data_array_read_api_get_array_meta_data_response_uid",
    "DataArrayReadApiGetArrayRequestFormat": ".data_array_read_api_get_array_request_format",
    "DataArrayReadApiGetArrayResponse": ".data_array_read_api_get_array_response",
    "DataArrayReadApiGetArrayResponseData": ".data_array_read_api_get_array_response_data",
    "DataArrayReadApiGetArrayResponseUid": ".data_array_read_api_get_array_response_uid",
    "DataArrayReadApiGetObjectArraysResponseItem": ".data_array_read_api_get_object_arrays_response_item",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType": ".data_array_read_api_get_object_arrays_response_item_array_type",
    "DataArrayReadApiGetObjectArraysResponseItemUid": ".data_array_read_api_get_object_arrays_response_item_uid",
    "ObjectsReadApiGetDataObjectRequestFormat": ".objects_read_api_get_data_object_request_format",
    "ObjectsReadApiGetDataObjectResponseItem": ".objects_read_api_get_data_object_response_item",
    "ObjectsReadApiGetDataObjectResponseItemCitation": ".objects_read_api_get_data_object_response_item_citation",
    "ResourcesReadApiGraphResourcesResponseItem": ".resources_read_api_graph_resources_response_item",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus": ".resources_read_api_graph_resources_response_item_active_status",
    "ResourcesReadApiGraphSourcesResponseItem": ".resources_read_api_graph_sources_response_item",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus": ".resources_read_api_graph_sources_response_item_active_status",
    "ResourcesReadApiGraphTargetsResponseItem": ".resources_read_api_graph_targets_response_item",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus": ".resources_read_api_graph_targets_response_item_active_status",
    "ResourcesReadApiListDataspacesResponseItem": ".resources_read_api_list_dataspaces_response_item",
    "ResourcesReadApiListResourcesByTypesResponseItem": ".resources_read_api_list_resources_by_types_response_item",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus": ".resources_read_api_list_resources_by_types_response_item_active_status",
    "ResourcesReadApiListResourcesResponseItem": ".resources_read_api_list_resources_response_item",
    "ResourcesReadApiListResourcesResponseItemActiveStatus": ".resources_read_api_list_resources_response_item_active_status",
    "ResourcesReadApiListSourcesResponseItem": ".resources_read_api_list_sources_response_item",
    "ResourcesReadApiListSourcesResponseItemActiveStatus": ".resources_read_api_list_sources_response_item_active_status",
    "ResourcesReadApiListTargetsResponseItem": ".resources_read_api_list_targets_response_item",
    "ResourcesReadApiListTargetsResponseItemActiveStatus": ".resources_read_api_list_targets_response_item_active_status",
    "ResourcesReadApiListTypesResponseItem": ".resources_read_api_list_types_response_item",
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
    "DataArrayReadApiGetArrayMetaDataResponse",
    "DataArrayReadApiGetArrayMetaDataResponseArrayType",
    "DataArrayReadApiGetArrayMetaDataResponseUid",
    "DataArrayReadApiGetArrayRequestFormat",
    "DataArrayReadApiGetArrayResponse",
    "DataArrayReadApiGetArrayResponseData",
    "DataArrayReadApiGetArrayResponseUid",
    "DataArrayReadApiGetObjectArraysResponseItem",
    "DataArrayReadApiGetObjectArraysResponseItemArrayType",
    "DataArrayReadApiGetObjectArraysResponseItemUid",
    "ObjectsReadApiGetDataObjectRequestFormat",
    "ObjectsReadApiGetDataObjectResponseItem",
    "ObjectsReadApiGetDataObjectResponseItemCitation",
    "ResourcesReadApiGraphResourcesResponseItem",
    "ResourcesReadApiGraphResourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphSourcesResponseItem",
    "ResourcesReadApiGraphSourcesResponseItemActiveStatus",
    "ResourcesReadApiGraphTargetsResponseItem",
    "ResourcesReadApiGraphTargetsResponseItemActiveStatus",
    "ResourcesReadApiListDataspacesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItem",
    "ResourcesReadApiListResourcesByTypesResponseItemActiveStatus",
    "ResourcesReadApiListResourcesResponseItem",
    "ResourcesReadApiListResourcesResponseItemActiveStatus",
    "ResourcesReadApiListSourcesResponseItem",
    "ResourcesReadApiListSourcesResponseItemActiveStatus",
    "ResourcesReadApiListTargetsResponseItem",
    "ResourcesReadApiListTargetsResponseItemActiveStatus",
    "ResourcesReadApiListTypesResponseItem",
]
