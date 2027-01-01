



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .abac import Abac
    from .access_scope import AccessScope
    from .access_token import AccessToken
    from .additional_field_enum import AdditionalFieldEnum
    from .additional_field_json import AdditionalFieldJson
    from .additional_field_string import AdditionalFieldString
    from .api_token import ApiToken
    from .audit import Audit
    from .audit_entity_type import AuditEntityType
    from .client_role_mapping import ClientRoleMapping
    from .deleted_entity import DeletedEntity
    from .endorsement_dto import EndorsementDto
    from .enum_data_type import EnumDataType
    from .forbidden import Forbidden
    from .generate_secret_response import GenerateSecretResponse
    from .generic_error import GenericError
    from .o_auth_client import OAuthClient
    from .o_auth_token_response import OAuthTokenResponse
    from .organization import Organization
    from .organization_additional_fields_item import (
        OrganizationAdditionalFieldsItem,
        OrganizationAdditionalFieldsItem_Enum,
        OrganizationAdditionalFieldsItem_Json,
        OrganizationAdditionalFieldsItem_String,
    )
    from .organization_allowed_address_types_item import OrganizationAllowedAddressTypesItem
    from .organization_chart_dto import OrganizationChartDto
    from .organization_cost_breakdown import OrganizationCostBreakdown
    from .organization_dto import OrganizationDto
    from .organization_dto_system import OrganizationDtoSystem
    from .organization_form_dto import OrganizationFormDto
    from .organization_form_dto_additional_fields_item import (
        OrganizationFormDtoAdditionalFieldsItem,
        OrganizationFormDtoAdditionalFieldsItem_Enum,
        OrganizationFormDtoAdditionalFieldsItem_Json,
        OrganizationFormDtoAdditionalFieldsItem_String,
    )
    from .organization_form_dto_allowed_address_types_item import OrganizationFormDtoAllowedAddressTypesItem
    from .organization_form_dto_cost_breakdown import OrganizationFormDtoCostBreakdown
    from .organization_insurers_dto import OrganizationInsurersDto
    from .organization_name_dto import OrganizationNameDto
    from .organization_policy import OrganizationPolicy
    from .organization_policy_booking_fee_type import OrganizationPolicyBookingFeeType
    from .organization_policy_dto import OrganizationPolicyDto
    from .organization_policy_form_dto import OrganizationPolicyFormDto
    from .organization_policy_form_dto_booking_fee_type import OrganizationPolicyFormDtoBookingFeeType
    from .organization_policy_form_dto_technology_fee_type import OrganizationPolicyFormDtoTechnologyFeeType
    from .organization_policy_technology_fee_type import OrganizationPolicyTechnologyFeeType
    from .organization_token_dto import OrganizationTokenDto
    from .public_setup_response import PublicSetupResponse
    from .render_data_response import RenderDataResponse
    from .role import Role
    from .role_mapping import RoleMapping
    from .role_response import RoleResponse
    from .status import Status
    from .unauthorized import Unauthorized
    from .user import User
    from .user_dto import UserDto
    from .user_form_dto import UserFormDto
    from .user_mfa_type import UserMfaType
    from .user_profile_update import UserProfileUpdate
    from .user_profile_update_mfa_type import UserProfileUpdateMfaType
    from .user_token_dto import UserTokenDto
    from .where_filter import WhereFilter
_dynamic_imports: typing.Dict[str, str] = {
    "Abac": ".abac",
    "AccessScope": ".access_scope",
    "AccessToken": ".access_token",
    "AdditionalFieldEnum": ".additional_field_enum",
    "AdditionalFieldJson": ".additional_field_json",
    "AdditionalFieldString": ".additional_field_string",
    "ApiToken": ".api_token",
    "Audit": ".audit",
    "AuditEntityType": ".audit_entity_type",
    "ClientRoleMapping": ".client_role_mapping",
    "DeletedEntity": ".deleted_entity",
    "EndorsementDto": ".endorsement_dto",
    "EnumDataType": ".enum_data_type",
    "Forbidden": ".forbidden",
    "GenerateSecretResponse": ".generate_secret_response",
    "GenericError": ".generic_error",
    "OAuthClient": ".o_auth_client",
    "OAuthTokenResponse": ".o_auth_token_response",
    "Organization": ".organization",
    "OrganizationAdditionalFieldsItem": ".organization_additional_fields_item",
    "OrganizationAdditionalFieldsItem_Enum": ".organization_additional_fields_item",
    "OrganizationAdditionalFieldsItem_Json": ".organization_additional_fields_item",
    "OrganizationAdditionalFieldsItem_String": ".organization_additional_fields_item",
    "OrganizationAllowedAddressTypesItem": ".organization_allowed_address_types_item",
    "OrganizationChartDto": ".organization_chart_dto",
    "OrganizationCostBreakdown": ".organization_cost_breakdown",
    "OrganizationDto": ".organization_dto",
    "OrganizationDtoSystem": ".organization_dto_system",
    "OrganizationFormDto": ".organization_form_dto",
    "OrganizationFormDtoAdditionalFieldsItem": ".organization_form_dto_additional_fields_item",
    "OrganizationFormDtoAdditionalFieldsItem_Enum": ".organization_form_dto_additional_fields_item",
    "OrganizationFormDtoAdditionalFieldsItem_Json": ".organization_form_dto_additional_fields_item",
    "OrganizationFormDtoAdditionalFieldsItem_String": ".organization_form_dto_additional_fields_item",
    "OrganizationFormDtoAllowedAddressTypesItem": ".organization_form_dto_allowed_address_types_item",
    "OrganizationFormDtoCostBreakdown": ".organization_form_dto_cost_breakdown",
    "OrganizationInsurersDto": ".organization_insurers_dto",
    "OrganizationNameDto": ".organization_name_dto",
    "OrganizationPolicy": ".organization_policy",
    "OrganizationPolicyBookingFeeType": ".organization_policy_booking_fee_type",
    "OrganizationPolicyDto": ".organization_policy_dto",
    "OrganizationPolicyFormDto": ".organization_policy_form_dto",
    "OrganizationPolicyFormDtoBookingFeeType": ".organization_policy_form_dto_booking_fee_type",
    "OrganizationPolicyFormDtoTechnologyFeeType": ".organization_policy_form_dto_technology_fee_type",
    "OrganizationPolicyTechnologyFeeType": ".organization_policy_technology_fee_type",
    "OrganizationTokenDto": ".organization_token_dto",
    "PublicSetupResponse": ".public_setup_response",
    "RenderDataResponse": ".render_data_response",
    "Role": ".role",
    "RoleMapping": ".role_mapping",
    "RoleResponse": ".role_response",
    "Status": ".status",
    "Unauthorized": ".unauthorized",
    "User": ".user",
    "UserDto": ".user_dto",
    "UserFormDto": ".user_form_dto",
    "UserMfaType": ".user_mfa_type",
    "UserProfileUpdate": ".user_profile_update",
    "UserProfileUpdateMfaType": ".user_profile_update_mfa_type",
    "UserTokenDto": ".user_token_dto",
    "WhereFilter": ".where_filter",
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
    "Abac",
    "AccessScope",
    "AccessToken",
    "AdditionalFieldEnum",
    "AdditionalFieldJson",
    "AdditionalFieldString",
    "ApiToken",
    "Audit",
    "AuditEntityType",
    "ClientRoleMapping",
    "DeletedEntity",
    "EndorsementDto",
    "EnumDataType",
    "Forbidden",
    "GenerateSecretResponse",
    "GenericError",
    "OAuthClient",
    "OAuthTokenResponse",
    "Organization",
    "OrganizationAdditionalFieldsItem",
    "OrganizationAdditionalFieldsItem_Enum",
    "OrganizationAdditionalFieldsItem_Json",
    "OrganizationAdditionalFieldsItem_String",
    "OrganizationAllowedAddressTypesItem",
    "OrganizationChartDto",
    "OrganizationCostBreakdown",
    "OrganizationDto",
    "OrganizationDtoSystem",
    "OrganizationFormDto",
    "OrganizationFormDtoAdditionalFieldsItem",
    "OrganizationFormDtoAdditionalFieldsItem_Enum",
    "OrganizationFormDtoAdditionalFieldsItem_Json",
    "OrganizationFormDtoAdditionalFieldsItem_String",
    "OrganizationFormDtoAllowedAddressTypesItem",
    "OrganizationFormDtoCostBreakdown",
    "OrganizationInsurersDto",
    "OrganizationNameDto",
    "OrganizationPolicy",
    "OrganizationPolicyBookingFeeType",
    "OrganizationPolicyDto",
    "OrganizationPolicyFormDto",
    "OrganizationPolicyFormDtoBookingFeeType",
    "OrganizationPolicyFormDtoTechnologyFeeType",
    "OrganizationPolicyTechnologyFeeType",
    "OrganizationTokenDto",
    "PublicSetupResponse",
    "RenderDataResponse",
    "Role",
    "RoleMapping",
    "RoleResponse",
    "Status",
    "Unauthorized",
    "User",
    "UserDto",
    "UserFormDto",
    "UserMfaType",
    "UserProfileUpdate",
    "UserProfileUpdateMfaType",
    "UserTokenDto",
    "WhereFilter",
]
