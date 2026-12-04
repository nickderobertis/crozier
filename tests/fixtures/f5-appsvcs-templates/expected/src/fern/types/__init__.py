



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .errors_array import ErrorsArray
    from .errors_array_item import ErrorsArrayItem
    from .fast_application import FastApplication
    from .fast_application_definition import FastApplicationDefinition
    from .fast_application_definition_list import FastApplicationDefinitionList
    from .fast_application_delete_response import FastApplicationDeleteResponse
    from .fast_application_delete_response_message_item import FastApplicationDeleteResponseMessageItem
    from .fast_application_list import FastApplicationList
    from .fast_application_rendered_response import FastApplicationRenderedResponse
    from .fast_application_request import FastApplicationRequest
    from .fast_application_request_item import FastApplicationRequestItem
    from .fast_application_response import FastApplicationResponse
    from .fast_application_response_message_item import FastApplicationResponseMessageItem
    from .fast_as3app import FastAs3App
    from .fast_as3app_constants import FastAs3AppConstants
    from .fast_as3app_constants_fast import FastAs3AppConstantsFast
    from .fast_offbox_templatesets_response import FastOffboxTemplatesetsResponse
    from .fast_offbox_templatesets_response_methods_item import FastOffboxTemplatesetsResponseMethodsItem
    from .fast_response200 import FastResponse200
    from .fast_response400 import FastResponse400
    from .fast_response404 import FastResponse404
    from .fast_response405 import FastResponse405
    from .fast_response422 import FastResponse422
    from .fast_response500 import FastResponse500
    from .info import Info
    from .ipam_generic import IpamGeneric
    from .ipam_generic_release_method import IpamGenericReleaseMethod
    from .ipam_infoblox import IpamInfoblox
    from .ipam_infoblox_release_method import IpamInfobloxReleaseMethod
    from .links_definition import LinksDefinition
    from .object_definition import ObjectDefinition
    from .parameters_definition import ParametersDefinition
    from .settings import Settings
    from .settings_ipam_providers_item import (
        SettingsIpamProvidersItem,
        SettingsIpamProvidersItem_Generic,
        SettingsIpamProvidersItem_Infoblox,
    )
    from .settings_schema import SettingsSchema
    from .string_definition import StringDefinition
    from .task import Task
    from .task_list import TaskList
    from .template import Template
    from .template_http_forward import TemplateHttpForward
    from .template_list import TemplateList
    from .template_list_item import TemplateListItem
    from .template_name_list import TemplateNameList
    from .template_set import TemplateSet
    from .template_set_data_files_item import TemplateSetDataFilesItem
    from .template_set_list import TemplateSetList
    from .template_set_schemas_item import TemplateSetSchemasItem
    from .uuid_ import Uuid
_dynamic_imports: typing.Dict[str, str] = {
    "ErrorsArray": ".errors_array",
    "ErrorsArrayItem": ".errors_array_item",
    "FastApplication": ".fast_application",
    "FastApplicationDefinition": ".fast_application_definition",
    "FastApplicationDefinitionList": ".fast_application_definition_list",
    "FastApplicationDeleteResponse": ".fast_application_delete_response",
    "FastApplicationDeleteResponseMessageItem": ".fast_application_delete_response_message_item",
    "FastApplicationList": ".fast_application_list",
    "FastApplicationRenderedResponse": ".fast_application_rendered_response",
    "FastApplicationRequest": ".fast_application_request",
    "FastApplicationRequestItem": ".fast_application_request_item",
    "FastApplicationResponse": ".fast_application_response",
    "FastApplicationResponseMessageItem": ".fast_application_response_message_item",
    "FastAs3App": ".fast_as3app",
    "FastAs3AppConstants": ".fast_as3app_constants",
    "FastAs3AppConstantsFast": ".fast_as3app_constants_fast",
    "FastOffboxTemplatesetsResponse": ".fast_offbox_templatesets_response",
    "FastOffboxTemplatesetsResponseMethodsItem": ".fast_offbox_templatesets_response_methods_item",
    "FastResponse200": ".fast_response200",
    "FastResponse400": ".fast_response400",
    "FastResponse404": ".fast_response404",
    "FastResponse405": ".fast_response405",
    "FastResponse422": ".fast_response422",
    "FastResponse500": ".fast_response500",
    "Info": ".info",
    "IpamGeneric": ".ipam_generic",
    "IpamGenericReleaseMethod": ".ipam_generic_release_method",
    "IpamInfoblox": ".ipam_infoblox",
    "IpamInfobloxReleaseMethod": ".ipam_infoblox_release_method",
    "LinksDefinition": ".links_definition",
    "ObjectDefinition": ".object_definition",
    "ParametersDefinition": ".parameters_definition",
    "Settings": ".settings",
    "SettingsIpamProvidersItem": ".settings_ipam_providers_item",
    "SettingsIpamProvidersItem_Generic": ".settings_ipam_providers_item",
    "SettingsIpamProvidersItem_Infoblox": ".settings_ipam_providers_item",
    "SettingsSchema": ".settings_schema",
    "StringDefinition": ".string_definition",
    "Task": ".task",
    "TaskList": ".task_list",
    "Template": ".template",
    "TemplateHttpForward": ".template_http_forward",
    "TemplateList": ".template_list",
    "TemplateListItem": ".template_list_item",
    "TemplateNameList": ".template_name_list",
    "TemplateSet": ".template_set",
    "TemplateSetDataFilesItem": ".template_set_data_files_item",
    "TemplateSetList": ".template_set_list",
    "TemplateSetSchemasItem": ".template_set_schemas_item",
    "Uuid": ".uuid_",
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
    "ErrorsArray",
    "ErrorsArrayItem",
    "FastApplication",
    "FastApplicationDefinition",
    "FastApplicationDefinitionList",
    "FastApplicationDeleteResponse",
    "FastApplicationDeleteResponseMessageItem",
    "FastApplicationList",
    "FastApplicationRenderedResponse",
    "FastApplicationRequest",
    "FastApplicationRequestItem",
    "FastApplicationResponse",
    "FastApplicationResponseMessageItem",
    "FastAs3App",
    "FastAs3AppConstants",
    "FastAs3AppConstantsFast",
    "FastOffboxTemplatesetsResponse",
    "FastOffboxTemplatesetsResponseMethodsItem",
    "FastResponse200",
    "FastResponse400",
    "FastResponse404",
    "FastResponse405",
    "FastResponse422",
    "FastResponse500",
    "Info",
    "IpamGeneric",
    "IpamGenericReleaseMethod",
    "IpamInfoblox",
    "IpamInfobloxReleaseMethod",
    "LinksDefinition",
    "ObjectDefinition",
    "ParametersDefinition",
    "Settings",
    "SettingsIpamProvidersItem",
    "SettingsIpamProvidersItem_Generic",
    "SettingsIpamProvidersItem_Infoblox",
    "SettingsSchema",
    "StringDefinition",
    "Task",
    "TaskList",
    "Template",
    "TemplateHttpForward",
    "TemplateList",
    "TemplateListItem",
    "TemplateNameList",
    "TemplateSet",
    "TemplateSetDataFilesItem",
    "TemplateSetList",
    "TemplateSetSchemasItem",
    "Uuid",
]
