



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .get_customer_dashboards_request_sort_order import GetCustomerDashboardsRequestSortOrder
    from .get_customer_dashboards_request_sort_property import GetCustomerDashboardsRequestSortProperty
    from .get_edge_dashboards_request_sort_order import GetEdgeDashboardsRequestSortOrder
    from .get_edge_dashboards_request_sort_property import GetEdgeDashboardsRequestSortProperty
    from .get_tenant_dashboards1request_sort_order import GetTenantDashboards1RequestSortOrder
    from .get_tenant_dashboards1request_sort_property import GetTenantDashboards1RequestSortProperty
    from .get_tenant_dashboards_request_sort_order import GetTenantDashboardsRequestSortOrder
    from .get_tenant_dashboards_request_sort_property import GetTenantDashboardsRequestSortProperty
_dynamic_imports: typing.Dict[str, str] = {
    "GetCustomerDashboardsRequestSortOrder": ".get_customer_dashboards_request_sort_order",
    "GetCustomerDashboardsRequestSortProperty": ".get_customer_dashboards_request_sort_property",
    "GetEdgeDashboardsRequestSortOrder": ".get_edge_dashboards_request_sort_order",
    "GetEdgeDashboardsRequestSortProperty": ".get_edge_dashboards_request_sort_property",
    "GetTenantDashboards1RequestSortOrder": ".get_tenant_dashboards1request_sort_order",
    "GetTenantDashboards1RequestSortProperty": ".get_tenant_dashboards1request_sort_property",
    "GetTenantDashboardsRequestSortOrder": ".get_tenant_dashboards_request_sort_order",
    "GetTenantDashboardsRequestSortProperty": ".get_tenant_dashboards_request_sort_property",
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
    "GetCustomerDashboardsRequestSortOrder",
    "GetCustomerDashboardsRequestSortProperty",
    "GetEdgeDashboardsRequestSortOrder",
    "GetEdgeDashboardsRequestSortProperty",
    "GetTenantDashboards1RequestSortOrder",
    "GetTenantDashboards1RequestSortProperty",
    "GetTenantDashboardsRequestSortOrder",
    "GetTenantDashboardsRequestSortProperty",
]
