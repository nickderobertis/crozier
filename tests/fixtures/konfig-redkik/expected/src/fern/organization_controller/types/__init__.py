



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .organization_form_dto_creation_additional_fields_item import (
        OrganizationFormDtoCreationAdditionalFieldsItem,
        OrganizationFormDtoCreationAdditionalFieldsItem_Enum,
        OrganizationFormDtoCreationAdditionalFieldsItem_Json,
        OrganizationFormDtoCreationAdditionalFieldsItem_String,
    )
    from .organization_form_dto_creation_allowed_address_types_item import (
        OrganizationFormDtoCreationAllowedAddressTypesItem,
    )
    from .organization_form_dto_creation_cost_breakdown import OrganizationFormDtoCreationCostBreakdown
    from .organization_form_dto_update_additional_fields_item import (
        OrganizationFormDtoUpdateAdditionalFieldsItem,
        OrganizationFormDtoUpdateAdditionalFieldsItem_Enum,
        OrganizationFormDtoUpdateAdditionalFieldsItem_Json,
        OrganizationFormDtoUpdateAdditionalFieldsItem_String,
    )
    from .organization_form_dto_update_allowed_address_types_item import (
        OrganizationFormDtoUpdateAllowedAddressTypesItem,
    )
    from .organization_form_dto_update_cost_breakdown import OrganizationFormDtoUpdateCostBreakdown
    from .organizations_fetch_api_tokens_response import OrganizationsFetchApiTokensResponse
    from .organizations_fetch_endorsements_response import OrganizationsFetchEndorsementsResponse
    from .organizations_fetch_response import OrganizationsFetchResponse
_dynamic_imports: typing.Dict[str, str] = {
    "OrganizationFormDtoCreationAdditionalFieldsItem": ".organization_form_dto_creation_additional_fields_item",
    "OrganizationFormDtoCreationAdditionalFieldsItem_Enum": ".organization_form_dto_creation_additional_fields_item",
    "OrganizationFormDtoCreationAdditionalFieldsItem_Json": ".organization_form_dto_creation_additional_fields_item",
    "OrganizationFormDtoCreationAdditionalFieldsItem_String": ".organization_form_dto_creation_additional_fields_item",
    "OrganizationFormDtoCreationAllowedAddressTypesItem": ".organization_form_dto_creation_allowed_address_types_item",
    "OrganizationFormDtoCreationCostBreakdown": ".organization_form_dto_creation_cost_breakdown",
    "OrganizationFormDtoUpdateAdditionalFieldsItem": ".organization_form_dto_update_additional_fields_item",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_Enum": ".organization_form_dto_update_additional_fields_item",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_Json": ".organization_form_dto_update_additional_fields_item",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_String": ".organization_form_dto_update_additional_fields_item",
    "OrganizationFormDtoUpdateAllowedAddressTypesItem": ".organization_form_dto_update_allowed_address_types_item",
    "OrganizationFormDtoUpdateCostBreakdown": ".organization_form_dto_update_cost_breakdown",
    "OrganizationsFetchApiTokensResponse": ".organizations_fetch_api_tokens_response",
    "OrganizationsFetchEndorsementsResponse": ".organizations_fetch_endorsements_response",
    "OrganizationsFetchResponse": ".organizations_fetch_response",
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
    "OrganizationFormDtoCreationAdditionalFieldsItem",
    "OrganizationFormDtoCreationAdditionalFieldsItem_Enum",
    "OrganizationFormDtoCreationAdditionalFieldsItem_Json",
    "OrganizationFormDtoCreationAdditionalFieldsItem_String",
    "OrganizationFormDtoCreationAllowedAddressTypesItem",
    "OrganizationFormDtoCreationCostBreakdown",
    "OrganizationFormDtoUpdateAdditionalFieldsItem",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_Enum",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_Json",
    "OrganizationFormDtoUpdateAdditionalFieldsItem_String",
    "OrganizationFormDtoUpdateAllowedAddressTypesItem",
    "OrganizationFormDtoUpdateCostBreakdown",
    "OrganizationsFetchApiTokensResponse",
    "OrganizationsFetchEndorsementsResponse",
    "OrganizationsFetchResponse",
]
