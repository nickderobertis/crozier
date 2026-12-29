



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .download_resource_if_changed_request_resource_type import DownloadResourceIfChangedRequestResourceType
    from .download_resource_if_changed_request_scope import DownloadResourceIfChangedRequestScope
    from .get_lwm2m_list_objects_page_request_sort_order import GetLwm2MListObjectsPageRequestSortOrder
    from .get_lwm2m_list_objects_page_request_sort_property import GetLwm2MListObjectsPageRequestSortProperty
    from .get_lwm2m_list_objects_request_sort_order import GetLwm2MListObjectsRequestSortOrder
    from .get_lwm2m_list_objects_request_sort_property import GetLwm2MListObjectsRequestSortProperty
    from .get_resource_info_request_resource_type import GetResourceInfoRequestResourceType
    from .get_resource_info_request_scope import GetResourceInfoRequestScope
    from .get_resources_request_resource_sub_type import GetResourcesRequestResourceSubType
    from .get_resources_request_resource_type import GetResourcesRequestResourceType
    from .get_resources_request_sort_order import GetResourcesRequestSortOrder
    from .get_resources_request_sort_property import GetResourcesRequestSortProperty
    from .get_resources_response import GetResourcesResponse
    from .get_tenant_resources_request_sort_order import GetTenantResourcesRequestSortOrder
    from .get_tenant_resources_request_sort_property import GetTenantResourcesRequestSortProperty
_dynamic_imports: typing.Dict[str, str] = {
    "DownloadResourceIfChangedRequestResourceType": ".download_resource_if_changed_request_resource_type",
    "DownloadResourceIfChangedRequestScope": ".download_resource_if_changed_request_scope",
    "GetLwm2MListObjectsPageRequestSortOrder": ".get_lwm2m_list_objects_page_request_sort_order",
    "GetLwm2MListObjectsPageRequestSortProperty": ".get_lwm2m_list_objects_page_request_sort_property",
    "GetLwm2MListObjectsRequestSortOrder": ".get_lwm2m_list_objects_request_sort_order",
    "GetLwm2MListObjectsRequestSortProperty": ".get_lwm2m_list_objects_request_sort_property",
    "GetResourceInfoRequestResourceType": ".get_resource_info_request_resource_type",
    "GetResourceInfoRequestScope": ".get_resource_info_request_scope",
    "GetResourcesRequestResourceSubType": ".get_resources_request_resource_sub_type",
    "GetResourcesRequestResourceType": ".get_resources_request_resource_type",
    "GetResourcesRequestSortOrder": ".get_resources_request_sort_order",
    "GetResourcesRequestSortProperty": ".get_resources_request_sort_property",
    "GetResourcesResponse": ".get_resources_response",
    "GetTenantResourcesRequestSortOrder": ".get_tenant_resources_request_sort_order",
    "GetTenantResourcesRequestSortProperty": ".get_tenant_resources_request_sort_property",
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
    "DownloadResourceIfChangedRequestResourceType",
    "DownloadResourceIfChangedRequestScope",
    "GetLwm2MListObjectsPageRequestSortOrder",
    "GetLwm2MListObjectsPageRequestSortProperty",
    "GetLwm2MListObjectsRequestSortOrder",
    "GetLwm2MListObjectsRequestSortProperty",
    "GetResourceInfoRequestResourceType",
    "GetResourceInfoRequestScope",
    "GetResourcesRequestResourceSubType",
    "GetResourcesRequestResourceType",
    "GetResourcesRequestSortOrder",
    "GetResourcesRequestSortProperty",
    "GetResourcesResponse",
    "GetTenantResourcesRequestSortOrder",
    "GetTenantResourcesRequestSortProperty",
]
