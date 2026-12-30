



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_bundle_widget_types_infos_request_deprecated_filter import (
        GetBundleWidgetTypesInfosRequestDeprecatedFilter,
    )
    from .get_bundle_widget_types_infos_request_sort_order import GetBundleWidgetTypesInfosRequestSortOrder
    from .get_bundle_widget_types_infos_request_sort_property import GetBundleWidgetTypesInfosRequestSortProperty
    from .get_bundle_widget_types_infos_request_widget_type_list_item import (
        GetBundleWidgetTypesInfosRequestWidgetTypeListItem,
    )
    from .get_bundle_widget_types_infos_response import GetBundleWidgetTypesInfosResponse
    from .get_bundle_widget_types_request_deprecated_filter import GetBundleWidgetTypesRequestDeprecatedFilter
    from .get_bundle_widget_types_request_sort_order import GetBundleWidgetTypesRequestSortOrder
    from .get_bundle_widget_types_request_sort_property import GetBundleWidgetTypesRequestSortProperty
    from .get_bundle_widget_types_request_widget_type_list_item import GetBundleWidgetTypesRequestWidgetTypeListItem
    from .get_bundle_widget_types_response import GetBundleWidgetTypesResponse
_dynamic_imports: typing.Dict[str, str] = {
    "GetBundleWidgetTypesInfosRequestDeprecatedFilter": ".get_bundle_widget_types_infos_request_deprecated_filter",
    "GetBundleWidgetTypesInfosRequestSortOrder": ".get_bundle_widget_types_infos_request_sort_order",
    "GetBundleWidgetTypesInfosRequestSortProperty": ".get_bundle_widget_types_infos_request_sort_property",
    "GetBundleWidgetTypesInfosRequestWidgetTypeListItem": ".get_bundle_widget_types_infos_request_widget_type_list_item",
    "GetBundleWidgetTypesInfosResponse": ".get_bundle_widget_types_infos_response",
    "GetBundleWidgetTypesRequestDeprecatedFilter": ".get_bundle_widget_types_request_deprecated_filter",
    "GetBundleWidgetTypesRequestSortOrder": ".get_bundle_widget_types_request_sort_order",
    "GetBundleWidgetTypesRequestSortProperty": ".get_bundle_widget_types_request_sort_property",
    "GetBundleWidgetTypesRequestWidgetTypeListItem": ".get_bundle_widget_types_request_widget_type_list_item",
    "GetBundleWidgetTypesResponse": ".get_bundle_widget_types_response",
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
    "GetBundleWidgetTypesInfosRequestDeprecatedFilter",
    "GetBundleWidgetTypesInfosRequestSortOrder",
    "GetBundleWidgetTypesInfosRequestSortProperty",
    "GetBundleWidgetTypesInfosRequestWidgetTypeListItem",
    "GetBundleWidgetTypesInfosResponse",
    "GetBundleWidgetTypesRequestDeprecatedFilter",
    "GetBundleWidgetTypesRequestSortOrder",
    "GetBundleWidgetTypesRequestSortProperty",
    "GetBundleWidgetTypesRequestWidgetTypeListItem",
    "GetBundleWidgetTypesResponse",
]
