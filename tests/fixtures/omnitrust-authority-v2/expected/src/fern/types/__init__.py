



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .api_key_secret_content import ApiKeySecretContent
    from .attribute_callback import AttributeCallback
    from .attribute_callback_mapping import AttributeCallbackMapping
    from .attribute_constraint_type import AttributeConstraintType
    from .attribute_content_type import AttributeContentType
    from .attribute_resource import AttributeResource
    from .attribute_type import AttributeType
    from .attribute_value_target import AttributeValueTarget
    from .attribute_version import AttributeVersion
    from .authentication_service_exception_dto import AuthenticationServiceExceptionDto
    from .authority_provider_instance_dto import AuthorityProviderInstanceDto
    from .authority_provider_instance_request_dto import AuthorityProviderInstanceRequestDto
    from .base_attribute_constraint import (
        BaseAttributeConstraint,
        BaseAttributeConstraint_DateTime,
        BaseAttributeConstraint_JsonSchema,
        BaseAttributeConstraint_Range,
        BaseAttributeConstraint_RegExp,
    )
    from .base_attribute_content_dto_v2 import BaseAttributeContentDtoV2
    from .base_attribute_content_dto_v3 import (
        BaseAttributeContentDtoV3,
        BaseAttributeContentDtoV3_Boolean,
        BaseAttributeContentDtoV3_Codeblock,
        BaseAttributeContentDtoV3_Date,
        BaseAttributeContentDtoV3_Datetime,
        BaseAttributeContentDtoV3_File,
        BaseAttributeContentDtoV3_Float,
        BaseAttributeContentDtoV3_Integer,
        BaseAttributeContentDtoV3_Object,
        BaseAttributeContentDtoV3_Resource,
        BaseAttributeContentDtoV3_String,
        BaseAttributeContentDtoV3_Text,
        BaseAttributeContentDtoV3_Time,
    )
    from .base_attribute_dto import BaseAttributeDto
    from .base_attribute_dto_v2 import (
        BaseAttributeDtoV2,
        BaseAttributeDtoV2_Custom,
        BaseAttributeDtoV2_Data,
        BaseAttributeDtoV2_Group,
        BaseAttributeDtoV2_Info,
        BaseAttributeDtoV2_Meta,
    )
    from .base_attribute_dto_v3 import (
        BaseAttributeDtoV3,
        BaseAttributeDtoV3_Custom,
        BaseAttributeDtoV3_Data,
        BaseAttributeDtoV3_Group,
        BaseAttributeDtoV3_Info,
        BaseAttributeDtoV3_Meta,
    )
    from .basic_auth_secret_content import BasicAuthSecretContent
    from .boolean_attribute_content_v2 import BooleanAttributeContentV2
    from .boolean_attribute_content_v3 import BooleanAttributeContentV3
    from .ca_certificates_response_dto import CaCertificatesResponseDto
    from .certificate_data_response_dto import CertificateDataResponseDto
    from .certificate_identification_response_dto import CertificateIdentificationResponseDto
    from .certificate_operation_cancel_request_dto import CertificateOperationCancelRequestDto
    from .certificate_operation_status import CertificateOperationStatus
    from .certificate_operation_status_request_dto import CertificateOperationStatusRequestDto
    from .certificate_operation_status_response_dto import CertificateOperationStatusResponseDto
    from .certificate_request_format import CertificateRequestFormat
    from .certificate_revocation_list_response_dto import CertificateRevocationListResponseDto
    from .certificate_revocation_reason import CertificateRevocationReason
    from .certificate_type import CertificateType
    from .code_block_attribute_content_data import CodeBlockAttributeContentData
    from .code_block_attribute_content_v2 import CodeBlockAttributeContentV2
    from .code_block_attribute_content_v3 import CodeBlockAttributeContentV3
    from .credential_attribute_content_data import CredentialAttributeContentData
    from .credential_attribute_content_v2 import CredentialAttributeContentV2
    from .custom_attribute_properties import CustomAttributeProperties
    from .custom_attribute_v2 import CustomAttributeV2
    from .custom_attribute_v3 import CustomAttributeV3
    from .data_attribute_properties import DataAttributeProperties
    from .data_attribute_v2 import DataAttributeV2
    from .data_attribute_v3 import DataAttributeV3
    from .date_attribute_content_v2 import DateAttributeContentV2
    from .date_attribute_content_v3 import DateAttributeContentV3
    from .date_time_attribute_constraint import DateTimeAttributeConstraint
    from .date_time_attribute_constraint_data import DateTimeAttributeConstraintData
    from .date_time_attribute_content_v2 import DateTimeAttributeContentV2
    from .date_time_attribute_content_v3 import DateTimeAttributeContentV3
    from .endpoint_dto import EndpointDto
    from .error_message_dto import ErrorMessageDto
    from .extended_key_usage_mapped_field import ExtendedKeyUsageMappedField
    from .extension_mapped_field import ExtensionMappedField
    from .extension_value_encoding import ExtensionValueEncoding
    from .field_mapping import FieldMapping
    from .field_mapping_fields_item import FieldMappingFieldsItem
    from .field_source import FieldSource
    from .field_type import FieldType
    from .file_attribute_content_data import FileAttributeContentData
    from .file_attribute_content_v2 import FileAttributeContentV2
    from .file_attribute_content_v3 import FileAttributeContentV3
    from .float_attribute_content_v2 import FloatAttributeContentV2
    from .float_attribute_content_v3 import FloatAttributeContentV3
    from .function_group_code import FunctionGroupCode
    from .general_name_type import GeneralNameType
    from .generic_secret_content import GenericSecretContent
    from .group_attribute_v2 import GroupAttributeV2
    from .group_attribute_v3 import GroupAttributeV3
    from .health_dto import HealthDto
    from .health_status import HealthStatus
    from .info_attribute_properties import InfoAttributeProperties
    from .info_attribute_v2 import InfoAttributeV2
    from .info_attribute_v3 import InfoAttributeV3
    from .info_response import InfoResponse
    from .integer_attribute_content_v2 import IntegerAttributeContentV2
    from .integer_attribute_content_v3 import IntegerAttributeContentV3
    from .json_schema_attribute_constraint import JsonSchemaAttributeConstraint
    from .jwt_token_secret_content import JwtTokenSecretContent
    from .key_store_secret_content import KeyStoreSecretContent
    from .key_store_type import KeyStoreType
    from .key_usage_mapped_field import KeyUsageMappedField
    from .key_value_secret_content import KeyValueSecretContent
    from .mapped_field import (
        MappedField,
        MappedField_ExtendedKeyUsage,
        MappedField_Extension,
        MappedField_KeyUsage,
        MappedField_Rdn,
        MappedField_San,
    )
    from .metadata_attribute import MetadataAttribute
    from .metadata_attribute_properties import MetadataAttributeProperties
    from .metadata_attribute_v2 import MetadataAttributeV2
    from .metadata_attribute_v3 import MetadataAttributeV3
    from .object_attribute_content_v2 import ObjectAttributeContentV2
    from .object_attribute_content_v3 import ObjectAttributeContentV3
    from .object_type import ObjectType
    from .private_key_secret_content import PrivateKeySecretContent
    from .programming_language_enum import ProgrammingLanguageEnum
    from .protection_level import ProtectionLevel
    from .range_attribute_constraint import RangeAttributeConstraint
    from .range_attribute_constraint_data import RangeAttributeConstraintData
    from .rdn_mapped_field import RdnMappedField
    from .regexp_attribute_constraint import RegexpAttributeConstraint
    from .request_attribute import RequestAttribute, RequestAttribute_V2, RequestAttribute_V3
    from .request_attribute_v2 import RequestAttributeV2
    from .request_attribute_v3 import RequestAttributeV3
    from .resource_certificate_content_data import ResourceCertificateContentData
    from .resource_object_content import ResourceObjectContent
    from .resource_object_content_data import (
        ResourceObjectContentData,
        ResourceObjectContentData_Authorities,
        ResourceObjectContentData_Certificates,
        ResourceObjectContentData_Credentials,
        ResourceObjectContentData_Entities,
        ResourceObjectContentData_Locations,
        ResourceObjectContentData_Secrets,
    )
    from .resource_secret_content_data import ResourceSecretContentData
    from .resource_simple_content_data import ResourceSimpleContentData
    from .response_attribute import ResponseAttribute, ResponseAttribute_V2, ResponseAttribute_V3
    from .response_attribute_v2 import ResponseAttributeV2
    from .response_attribute_v3 import ResponseAttributeV3
    from .san_mapped_field import SanMappedField
    from .secret_attribute_content_data import SecretAttributeContentData
    from .secret_attribute_content_v2 import SecretAttributeContentV2
    from .secret_content import (
        SecretContent,
        SecretContent_ApiKey,
        SecretContent_BasicAuth,
        SecretContent_Generic,
        SecretContent_JwtToken,
        SecretContent_KeyStore,
        SecretContent_KeyValue,
        SecretContent_PrivateKey,
        SecretContent_SecretKey,
    )
    from .secret_key_secret_content import SecretKeySecretContent
    from .secret_type import SecretType
    from .source_param import SourceParam
    from .string_attribute_content_v2 import StringAttributeContentV2
    from .string_attribute_content_v3 import StringAttributeContentV3
    from .text_attribute_content_v2 import TextAttributeContentV2
    from .text_attribute_content_v3 import TextAttributeContentV3
    from .time_attribute_content_v2 import TimeAttributeContentV2
    from .time_attribute_content_v3 import TimeAttributeContentV3
    from .value_source import ValueSource
    from .value_source_type import ValueSourceType
_dynamic_imports: typing.Dict[str, str] = {
    "ApiKeySecretContent": ".api_key_secret_content",
    "AttributeCallback": ".attribute_callback",
    "AttributeCallbackMapping": ".attribute_callback_mapping",
    "AttributeConstraintType": ".attribute_constraint_type",
    "AttributeContentType": ".attribute_content_type",
    "AttributeResource": ".attribute_resource",
    "AttributeType": ".attribute_type",
    "AttributeValueTarget": ".attribute_value_target",
    "AttributeVersion": ".attribute_version",
    "AuthenticationServiceExceptionDto": ".authentication_service_exception_dto",
    "AuthorityProviderInstanceDto": ".authority_provider_instance_dto",
    "AuthorityProviderInstanceRequestDto": ".authority_provider_instance_request_dto",
    "BaseAttributeConstraint": ".base_attribute_constraint",
    "BaseAttributeConstraint_DateTime": ".base_attribute_constraint",
    "BaseAttributeConstraint_JsonSchema": ".base_attribute_constraint",
    "BaseAttributeConstraint_Range": ".base_attribute_constraint",
    "BaseAttributeConstraint_RegExp": ".base_attribute_constraint",
    "BaseAttributeContentDtoV2": ".base_attribute_content_dto_v2",
    "BaseAttributeContentDtoV3": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Boolean": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Codeblock": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Date": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Datetime": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_File": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Float": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Integer": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Object": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Resource": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_String": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Text": ".base_attribute_content_dto_v3",
    "BaseAttributeContentDtoV3_Time": ".base_attribute_content_dto_v3",
    "BaseAttributeDto": ".base_attribute_dto",
    "BaseAttributeDtoV2": ".base_attribute_dto_v2",
    "BaseAttributeDtoV2_Custom": ".base_attribute_dto_v2",
    "BaseAttributeDtoV2_Data": ".base_attribute_dto_v2",
    "BaseAttributeDtoV2_Group": ".base_attribute_dto_v2",
    "BaseAttributeDtoV2_Info": ".base_attribute_dto_v2",
    "BaseAttributeDtoV2_Meta": ".base_attribute_dto_v2",
    "BaseAttributeDtoV3": ".base_attribute_dto_v3",
    "BaseAttributeDtoV3_Custom": ".base_attribute_dto_v3",
    "BaseAttributeDtoV3_Data": ".base_attribute_dto_v3",
    "BaseAttributeDtoV3_Group": ".base_attribute_dto_v3",
    "BaseAttributeDtoV3_Info": ".base_attribute_dto_v3",
    "BaseAttributeDtoV3_Meta": ".base_attribute_dto_v3",
    "BasicAuthSecretContent": ".basic_auth_secret_content",
    "BooleanAttributeContentV2": ".boolean_attribute_content_v2",
    "BooleanAttributeContentV3": ".boolean_attribute_content_v3",
    "CaCertificatesResponseDto": ".ca_certificates_response_dto",
    "CertificateDataResponseDto": ".certificate_data_response_dto",
    "CertificateIdentificationResponseDto": ".certificate_identification_response_dto",
    "CertificateOperationCancelRequestDto": ".certificate_operation_cancel_request_dto",
    "CertificateOperationStatus": ".certificate_operation_status",
    "CertificateOperationStatusRequestDto": ".certificate_operation_status_request_dto",
    "CertificateOperationStatusResponseDto": ".certificate_operation_status_response_dto",
    "CertificateRequestFormat": ".certificate_request_format",
    "CertificateRevocationListResponseDto": ".certificate_revocation_list_response_dto",
    "CertificateRevocationReason": ".certificate_revocation_reason",
    "CertificateType": ".certificate_type",
    "CodeBlockAttributeContentData": ".code_block_attribute_content_data",
    "CodeBlockAttributeContentV2": ".code_block_attribute_content_v2",
    "CodeBlockAttributeContentV3": ".code_block_attribute_content_v3",
    "CredentialAttributeContentData": ".credential_attribute_content_data",
    "CredentialAttributeContentV2": ".credential_attribute_content_v2",
    "CustomAttributeProperties": ".custom_attribute_properties",
    "CustomAttributeV2": ".custom_attribute_v2",
    "CustomAttributeV3": ".custom_attribute_v3",
    "DataAttributeProperties": ".data_attribute_properties",
    "DataAttributeV2": ".data_attribute_v2",
    "DataAttributeV3": ".data_attribute_v3",
    "DateAttributeContentV2": ".date_attribute_content_v2",
    "DateAttributeContentV3": ".date_attribute_content_v3",
    "DateTimeAttributeConstraint": ".date_time_attribute_constraint",
    "DateTimeAttributeConstraintData": ".date_time_attribute_constraint_data",
    "DateTimeAttributeContentV2": ".date_time_attribute_content_v2",
    "DateTimeAttributeContentV3": ".date_time_attribute_content_v3",
    "EndpointDto": ".endpoint_dto",
    "ErrorMessageDto": ".error_message_dto",
    "ExtendedKeyUsageMappedField": ".extended_key_usage_mapped_field",
    "ExtensionMappedField": ".extension_mapped_field",
    "ExtensionValueEncoding": ".extension_value_encoding",
    "FieldMapping": ".field_mapping",
    "FieldMappingFieldsItem": ".field_mapping_fields_item",
    "FieldSource": ".field_source",
    "FieldType": ".field_type",
    "FileAttributeContentData": ".file_attribute_content_data",
    "FileAttributeContentV2": ".file_attribute_content_v2",
    "FileAttributeContentV3": ".file_attribute_content_v3",
    "FloatAttributeContentV2": ".float_attribute_content_v2",
    "FloatAttributeContentV3": ".float_attribute_content_v3",
    "FunctionGroupCode": ".function_group_code",
    "GeneralNameType": ".general_name_type",
    "GenericSecretContent": ".generic_secret_content",
    "GroupAttributeV2": ".group_attribute_v2",
    "GroupAttributeV3": ".group_attribute_v3",
    "HealthDto": ".health_dto",
    "HealthStatus": ".health_status",
    "InfoAttributeProperties": ".info_attribute_properties",
    "InfoAttributeV2": ".info_attribute_v2",
    "InfoAttributeV3": ".info_attribute_v3",
    "InfoResponse": ".info_response",
    "IntegerAttributeContentV2": ".integer_attribute_content_v2",
    "IntegerAttributeContentV3": ".integer_attribute_content_v3",
    "JsonSchemaAttributeConstraint": ".json_schema_attribute_constraint",
    "JwtTokenSecretContent": ".jwt_token_secret_content",
    "KeyStoreSecretContent": ".key_store_secret_content",
    "KeyStoreType": ".key_store_type",
    "KeyUsageMappedField": ".key_usage_mapped_field",
    "KeyValueSecretContent": ".key_value_secret_content",
    "MappedField": ".mapped_field",
    "MappedField_ExtendedKeyUsage": ".mapped_field",
    "MappedField_Extension": ".mapped_field",
    "MappedField_KeyUsage": ".mapped_field",
    "MappedField_Rdn": ".mapped_field",
    "MappedField_San": ".mapped_field",
    "MetadataAttribute": ".metadata_attribute",
    "MetadataAttributeProperties": ".metadata_attribute_properties",
    "MetadataAttributeV2": ".metadata_attribute_v2",
    "MetadataAttributeV3": ".metadata_attribute_v3",
    "ObjectAttributeContentV2": ".object_attribute_content_v2",
    "ObjectAttributeContentV3": ".object_attribute_content_v3",
    "ObjectType": ".object_type",
    "PrivateKeySecretContent": ".private_key_secret_content",
    "ProgrammingLanguageEnum": ".programming_language_enum",
    "ProtectionLevel": ".protection_level",
    "RangeAttributeConstraint": ".range_attribute_constraint",
    "RangeAttributeConstraintData": ".range_attribute_constraint_data",
    "RdnMappedField": ".rdn_mapped_field",
    "RegexpAttributeConstraint": ".regexp_attribute_constraint",
    "RequestAttribute": ".request_attribute",
    "RequestAttributeV2": ".request_attribute_v2",
    "RequestAttributeV3": ".request_attribute_v3",
    "RequestAttribute_V2": ".request_attribute",
    "RequestAttribute_V3": ".request_attribute",
    "ResourceCertificateContentData": ".resource_certificate_content_data",
    "ResourceObjectContent": ".resource_object_content",
    "ResourceObjectContentData": ".resource_object_content_data",
    "ResourceObjectContentData_Authorities": ".resource_object_content_data",
    "ResourceObjectContentData_Certificates": ".resource_object_content_data",
    "ResourceObjectContentData_Credentials": ".resource_object_content_data",
    "ResourceObjectContentData_Entities": ".resource_object_content_data",
    "ResourceObjectContentData_Locations": ".resource_object_content_data",
    "ResourceObjectContentData_Secrets": ".resource_object_content_data",
    "ResourceSecretContentData": ".resource_secret_content_data",
    "ResourceSimpleContentData": ".resource_simple_content_data",
    "ResponseAttribute": ".response_attribute",
    "ResponseAttributeV2": ".response_attribute_v2",
    "ResponseAttributeV3": ".response_attribute_v3",
    "ResponseAttribute_V2": ".response_attribute",
    "ResponseAttribute_V3": ".response_attribute",
    "SanMappedField": ".san_mapped_field",
    "SecretAttributeContentData": ".secret_attribute_content_data",
    "SecretAttributeContentV2": ".secret_attribute_content_v2",
    "SecretContent": ".secret_content",
    "SecretContent_ApiKey": ".secret_content",
    "SecretContent_BasicAuth": ".secret_content",
    "SecretContent_Generic": ".secret_content",
    "SecretContent_JwtToken": ".secret_content",
    "SecretContent_KeyStore": ".secret_content",
    "SecretContent_KeyValue": ".secret_content",
    "SecretContent_PrivateKey": ".secret_content",
    "SecretContent_SecretKey": ".secret_content",
    "SecretKeySecretContent": ".secret_key_secret_content",
    "SecretType": ".secret_type",
    "SourceParam": ".source_param",
    "StringAttributeContentV2": ".string_attribute_content_v2",
    "StringAttributeContentV3": ".string_attribute_content_v3",
    "TextAttributeContentV2": ".text_attribute_content_v2",
    "TextAttributeContentV3": ".text_attribute_content_v3",
    "TimeAttributeContentV2": ".time_attribute_content_v2",
    "TimeAttributeContentV3": ".time_attribute_content_v3",
    "ValueSource": ".value_source",
    "ValueSourceType": ".value_source_type",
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
    "ApiKeySecretContent",
    "AttributeCallback",
    "AttributeCallbackMapping",
    "AttributeConstraintType",
    "AttributeContentType",
    "AttributeResource",
    "AttributeType",
    "AttributeValueTarget",
    "AttributeVersion",
    "AuthenticationServiceExceptionDto",
    "AuthorityProviderInstanceDto",
    "AuthorityProviderInstanceRequestDto",
    "BaseAttributeConstraint",
    "BaseAttributeConstraint_DateTime",
    "BaseAttributeConstraint_JsonSchema",
    "BaseAttributeConstraint_Range",
    "BaseAttributeConstraint_RegExp",
    "BaseAttributeContentDtoV2",
    "BaseAttributeContentDtoV3",
    "BaseAttributeContentDtoV3_Boolean",
    "BaseAttributeContentDtoV3_Codeblock",
    "BaseAttributeContentDtoV3_Date",
    "BaseAttributeContentDtoV3_Datetime",
    "BaseAttributeContentDtoV3_File",
    "BaseAttributeContentDtoV3_Float",
    "BaseAttributeContentDtoV3_Integer",
    "BaseAttributeContentDtoV3_Object",
    "BaseAttributeContentDtoV3_Resource",
    "BaseAttributeContentDtoV3_String",
    "BaseAttributeContentDtoV3_Text",
    "BaseAttributeContentDtoV3_Time",
    "BaseAttributeDto",
    "BaseAttributeDtoV2",
    "BaseAttributeDtoV2_Custom",
    "BaseAttributeDtoV2_Data",
    "BaseAttributeDtoV2_Group",
    "BaseAttributeDtoV2_Info",
    "BaseAttributeDtoV2_Meta",
    "BaseAttributeDtoV3",
    "BaseAttributeDtoV3_Custom",
    "BaseAttributeDtoV3_Data",
    "BaseAttributeDtoV3_Group",
    "BaseAttributeDtoV3_Info",
    "BaseAttributeDtoV3_Meta",
    "BasicAuthSecretContent",
    "BooleanAttributeContentV2",
    "BooleanAttributeContentV3",
    "CaCertificatesResponseDto",
    "CertificateDataResponseDto",
    "CertificateIdentificationResponseDto",
    "CertificateOperationCancelRequestDto",
    "CertificateOperationStatus",
    "CertificateOperationStatusRequestDto",
    "CertificateOperationStatusResponseDto",
    "CertificateRequestFormat",
    "CertificateRevocationListResponseDto",
    "CertificateRevocationReason",
    "CertificateType",
    "CodeBlockAttributeContentData",
    "CodeBlockAttributeContentV2",
    "CodeBlockAttributeContentV3",
    "CredentialAttributeContentData",
    "CredentialAttributeContentV2",
    "CustomAttributeProperties",
    "CustomAttributeV2",
    "CustomAttributeV3",
    "DataAttributeProperties",
    "DataAttributeV2",
    "DataAttributeV3",
    "DateAttributeContentV2",
    "DateAttributeContentV3",
    "DateTimeAttributeConstraint",
    "DateTimeAttributeConstraintData",
    "DateTimeAttributeContentV2",
    "DateTimeAttributeContentV3",
    "EndpointDto",
    "ErrorMessageDto",
    "ExtendedKeyUsageMappedField",
    "ExtensionMappedField",
    "ExtensionValueEncoding",
    "FieldMapping",
    "FieldMappingFieldsItem",
    "FieldSource",
    "FieldType",
    "FileAttributeContentData",
    "FileAttributeContentV2",
    "FileAttributeContentV3",
    "FloatAttributeContentV2",
    "FloatAttributeContentV3",
    "FunctionGroupCode",
    "GeneralNameType",
    "GenericSecretContent",
    "GroupAttributeV2",
    "GroupAttributeV3",
    "HealthDto",
    "HealthStatus",
    "InfoAttributeProperties",
    "InfoAttributeV2",
    "InfoAttributeV3",
    "InfoResponse",
    "IntegerAttributeContentV2",
    "IntegerAttributeContentV3",
    "JsonSchemaAttributeConstraint",
    "JwtTokenSecretContent",
    "KeyStoreSecretContent",
    "KeyStoreType",
    "KeyUsageMappedField",
    "KeyValueSecretContent",
    "MappedField",
    "MappedField_ExtendedKeyUsage",
    "MappedField_Extension",
    "MappedField_KeyUsage",
    "MappedField_Rdn",
    "MappedField_San",
    "MetadataAttribute",
    "MetadataAttributeProperties",
    "MetadataAttributeV2",
    "MetadataAttributeV3",
    "ObjectAttributeContentV2",
    "ObjectAttributeContentV3",
    "ObjectType",
    "PrivateKeySecretContent",
    "ProgrammingLanguageEnum",
    "ProtectionLevel",
    "RangeAttributeConstraint",
    "RangeAttributeConstraintData",
    "RdnMappedField",
    "RegexpAttributeConstraint",
    "RequestAttribute",
    "RequestAttributeV2",
    "RequestAttributeV3",
    "RequestAttribute_V2",
    "RequestAttribute_V3",
    "ResourceCertificateContentData",
    "ResourceObjectContent",
    "ResourceObjectContentData",
    "ResourceObjectContentData_Authorities",
    "ResourceObjectContentData_Certificates",
    "ResourceObjectContentData_Credentials",
    "ResourceObjectContentData_Entities",
    "ResourceObjectContentData_Locations",
    "ResourceObjectContentData_Secrets",
    "ResourceSecretContentData",
    "ResourceSimpleContentData",
    "ResponseAttribute",
    "ResponseAttributeV2",
    "ResponseAttributeV3",
    "ResponseAttribute_V2",
    "ResponseAttribute_V3",
    "SanMappedField",
    "SecretAttributeContentData",
    "SecretAttributeContentV2",
    "SecretContent",
    "SecretContent_ApiKey",
    "SecretContent_BasicAuth",
    "SecretContent_Generic",
    "SecretContent_JwtToken",
    "SecretContent_KeyStore",
    "SecretContent_KeyValue",
    "SecretContent_PrivateKey",
    "SecretContent_SecretKey",
    "SecretKeySecretContent",
    "SecretType",
    "SourceParam",
    "StringAttributeContentV2",
    "StringAttributeContentV3",
    "TextAttributeContentV2",
    "TextAttributeContentV3",
    "TimeAttributeContentV2",
    "TimeAttributeContentV3",
    "ValueSource",
    "ValueSourceType",
]
