



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .customer_id import CustomerId
    from .customer_id_entity_type import CustomerIdEntityType
    from .dashboard import Dashboard
    from .dashboard_id import DashboardId
    from .dashboard_id_entity_type import DashboardIdEntityType
    from .dashboard_info import DashboardInfo
    from .entity_id import EntityId
    from .entity_id_entity_type import EntityIdEntityType
    from .entity_info import EntityInfo
    from .has_id_object import HasIdObject
    from .home_dashboard_info import HomeDashboardInfo
    from .json_node import JsonNode
    from .lw_m2m_instance import LwM2MInstance
    from .lw_m2m_object import LwM2MObject
    from .lw_m2m_resource_observe import LwM2MResourceObserve
    from .page_data_dashboard_info import PageDataDashboardInfo
    from .page_data_tb_resource_info import PageDataTbResourceInfo
    from .page_data_widget_type_info import PageDataWidgetTypeInfo
    from .page_data_widgets_bundle import PageDataWidgetsBundle
    from .resource_export_data import ResourceExportData
    from .resource_export_data_sub_type import ResourceExportDataSubType
    from .resource_export_data_type import ResourceExportDataType
    from .short_customer_info import ShortCustomerInfo
    from .tb_image_delete_result import TbImageDeleteResult
    from .tb_resource import TbResource
    from .tb_resource_delete_result import TbResourceDeleteResult
    from .tb_resource_id import TbResourceId
    from .tb_resource_id_entity_type import TbResourceIdEntityType
    from .tb_resource_info import TbResourceInfo
    from .tb_resource_info_resource_sub_type import TbResourceInfoResourceSubType
    from .tb_resource_info_resource_type import TbResourceInfoResourceType
    from .tb_resource_resource_sub_type import TbResourceResourceSubType
    from .tb_resource_resource_type import TbResourceResourceType
    from .tenant_id import TenantId
    from .tenant_id_entity_type import TenantIdEntityType
    from .widget_bundle_info import WidgetBundleInfo
    from .widget_type import WidgetType
    from .widget_type_details import WidgetTypeDetails
    from .widget_type_id import WidgetTypeId
    from .widget_type_id_entity_type import WidgetTypeIdEntityType
    from .widget_type_info import WidgetTypeInfo
    from .widgets_bundle import WidgetsBundle
    from .widgets_bundle_id import WidgetsBundleId
    from .widgets_bundle_id_entity_type import WidgetsBundleIdEntityType
_dynamic_imports: typing.Dict[str, str] = {
    "CustomerId": ".customer_id",
    "CustomerIdEntityType": ".customer_id_entity_type",
    "Dashboard": ".dashboard",
    "DashboardId": ".dashboard_id",
    "DashboardIdEntityType": ".dashboard_id_entity_type",
    "DashboardInfo": ".dashboard_info",
    "EntityId": ".entity_id",
    "EntityIdEntityType": ".entity_id_entity_type",
    "EntityInfo": ".entity_info",
    "HasIdObject": ".has_id_object",
    "HomeDashboardInfo": ".home_dashboard_info",
    "JsonNode": ".json_node",
    "LwM2MInstance": ".lw_m2m_instance",
    "LwM2MObject": ".lw_m2m_object",
    "LwM2MResourceObserve": ".lw_m2m_resource_observe",
    "PageDataDashboardInfo": ".page_data_dashboard_info",
    "PageDataTbResourceInfo": ".page_data_tb_resource_info",
    "PageDataWidgetTypeInfo": ".page_data_widget_type_info",
    "PageDataWidgetsBundle": ".page_data_widgets_bundle",
    "ResourceExportData": ".resource_export_data",
    "ResourceExportDataSubType": ".resource_export_data_sub_type",
    "ResourceExportDataType": ".resource_export_data_type",
    "ShortCustomerInfo": ".short_customer_info",
    "TbImageDeleteResult": ".tb_image_delete_result",
    "TbResource": ".tb_resource",
    "TbResourceDeleteResult": ".tb_resource_delete_result",
    "TbResourceId": ".tb_resource_id",
    "TbResourceIdEntityType": ".tb_resource_id_entity_type",
    "TbResourceInfo": ".tb_resource_info",
    "TbResourceInfoResourceSubType": ".tb_resource_info_resource_sub_type",
    "TbResourceInfoResourceType": ".tb_resource_info_resource_type",
    "TbResourceResourceSubType": ".tb_resource_resource_sub_type",
    "TbResourceResourceType": ".tb_resource_resource_type",
    "TenantId": ".tenant_id",
    "TenantIdEntityType": ".tenant_id_entity_type",
    "WidgetBundleInfo": ".widget_bundle_info",
    "WidgetType": ".widget_type",
    "WidgetTypeDetails": ".widget_type_details",
    "WidgetTypeId": ".widget_type_id",
    "WidgetTypeIdEntityType": ".widget_type_id_entity_type",
    "WidgetTypeInfo": ".widget_type_info",
    "WidgetsBundle": ".widgets_bundle",
    "WidgetsBundleId": ".widgets_bundle_id",
    "WidgetsBundleIdEntityType": ".widgets_bundle_id_entity_type",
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
    "CustomerId",
    "CustomerIdEntityType",
    "Dashboard",
    "DashboardId",
    "DashboardIdEntityType",
    "DashboardInfo",
    "EntityId",
    "EntityIdEntityType",
    "EntityInfo",
    "HasIdObject",
    "HomeDashboardInfo",
    "JsonNode",
    "LwM2MInstance",
    "LwM2MObject",
    "LwM2MResourceObserve",
    "PageDataDashboardInfo",
    "PageDataTbResourceInfo",
    "PageDataWidgetTypeInfo",
    "PageDataWidgetsBundle",
    "ResourceExportData",
    "ResourceExportDataSubType",
    "ResourceExportDataType",
    "ShortCustomerInfo",
    "TbImageDeleteResult",
    "TbResource",
    "TbResourceDeleteResult",
    "TbResourceId",
    "TbResourceIdEntityType",
    "TbResourceInfo",
    "TbResourceInfoResourceSubType",
    "TbResourceInfoResourceType",
    "TbResourceResourceSubType",
    "TbResourceResourceType",
    "TenantId",
    "TenantIdEntityType",
    "WidgetBundleInfo",
    "WidgetType",
    "WidgetTypeDetails",
    "WidgetTypeId",
    "WidgetTypeIdEntityType",
    "WidgetTypeInfo",
    "WidgetsBundle",
    "WidgetsBundleId",
    "WidgetsBundleIdEntityType",
]
