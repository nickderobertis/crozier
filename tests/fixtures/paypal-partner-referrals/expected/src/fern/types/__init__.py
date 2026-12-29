



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .account import Account
    from .address_details import AddressDetails
    from .address_portable import AddressPortable
    from .bad_request_error_body import BadRequestErrorBody
    from .bank import Bank
    from .bank_account_type import BankAccountType
    from .bank_branch_location import BankBranchLocation
    from .bank_list import BankList
    from .beneficial_owners import BeneficialOwners
    from .billing_agreement import BillingAgreement
    from .billing_experience_preference import BillingExperiencePreference
    from .birth_details import BirthDetails
    from .business import Business
    from .business_address_detail import BusinessAddressDetail
    from .business_address_detail_list import BusinessAddressDetailList
    from .business_address_type import BusinessAddressType
    from .business_beneficial_owner import BusinessBeneficialOwner
    from .business_beneficial_owner_list import BusinessBeneficialOwnerList
    from .business_business_incorporation import BusinessBusinessIncorporation
    from .business_document import BusinessDocument
    from .business_document_list import BusinessDocumentList
    from .business_document_type import BusinessDocumentType
    from .business_entity import BusinessEntity
    from .business_industry import BusinessIndustry
    from .business_name import BusinessName
    from .business_name_detail import BusinessNameDetail
    from .business_name_detail_list import BusinessNameDetailList
    from .business_name_type import BusinessNameType
    from .business_phone_detail import BusinessPhoneDetail
    from .business_phone_detail_list import BusinessPhoneDetailList
    from .business_phone_type import BusinessPhoneType
    from .business_sub_type import BusinessSubType
    from .business_type import BusinessType
    from .business_type_info import BusinessTypeInfo
    from .capabilities import Capabilities
    from .capabilities_list import CapabilitiesList
    from .classic_api_integration import ClassicApiIntegration
    from .country_code import CountryCode
    from .country_code2 import CountryCode2
    from .country_transfer_method_currency_selection import CountryTransferMethodCurrencySelection
    from .country_transfer_method_currency_selection_list import CountryTransferMethodCurrencySelectionList
    from .create_referral_data_response import CreateReferralDataResponse
    from .currency_code import CurrencyCode
    from .currency_code2 import CurrencyCode2
    from .currency_code_list import CurrencyCodeList
    from .currency_range import CurrencyRange
    from .date_no_time import DateNoTime
    from .date_time import DateTime
    from .definitions_link_description_list import DefinitionsLinkDescriptionList
    from .dependent_process import DependentProcess
    from .dependent_process_list import DependentProcessList
    from .document import Document
    from .email import Email
    from .email_address import EmailAddress
    from .email_list import EmailList
    from .email_type import EmailType
    from .error400 import Error400
    from .error400message import Error400Message
    from .error400name import Error400Name
    from .error401 import Error401
    from .error401message import Error401Message
    from .error401name import Error401Name
    from .error403 import Error403
    from .error403message import Error403Message
    from .error403name import Error403Name
    from .error404 import Error404
    from .error404message import Error404Message
    from .error409 import Error409
    from .error409message import Error409Message
    from .error415 import Error415
    from .error415message import Error415Message
    from .error422 import Error422
    from .error422message import Error422Message
    from .error422name import Error422Name
    from .error500 import Error500
    from .error500message import Error500Message
    from .error500name import Error500Name
    from .error503 import Error503
    from .error503message import Error503Message
    from .error_default import (
        ErrorDefault,
        ErrorDefault_AuthenticationFailure,
        ErrorDefault_InternalServerError,
        ErrorDefault_InvalidRequest,
        ErrorDefault_NotAuthorized,
        ErrorDefault_ResourceConflict,
        ErrorDefault_ResourceNotFound,
        ErrorDefault_ServiceUnavailable,
        ErrorDefault_UnprocessableEntity,
        ErrorDefault_UnsupportedMediaType,
    )
    from .error_details import ErrorDetails
    from .error_link_description import ErrorLinkDescription
    from .error_link_description_method import ErrorLinkDescriptionMethod
    from .error_location import ErrorLocation
    from .file_reference import FileReference
    from .file_reference_list import FileReferenceList
    from .financial_instruments import FinancialInstruments
    from .first_party_details import FirstPartyDetails
    from .forbidden_error_body import ForbiddenErrorBody
    from .four_hundred import FourHundred
    from .four_hundred_details_item import (
        FourHundredDetailsItem,
        FourHundredDetailsItem_InvalidArrayLength,
        FourHundredDetailsItem_InvalidParameterSyntax,
        FourHundredDetailsItem_InvalidParameterValue,
        FourHundredDetailsItem_InvalidStringLength,
    )
    from .four_hundred_details_item_invalid_array_length import FourHundredDetailsItemInvalidArrayLength
    from .four_hundred_details_item_invalid_array_length_description import (
        FourHundredDetailsItemInvalidArrayLengthDescription,
    )
    from .four_hundred_details_item_invalid_parameter_syntax import FourHundredDetailsItemInvalidParameterSyntax
    from .four_hundred_details_item_invalid_parameter_syntax_description import (
        FourHundredDetailsItemInvalidParameterSyntaxDescription,
    )
    from .four_hundred_details_item_invalid_parameter_value import FourHundredDetailsItemInvalidParameterValue
    from .four_hundred_details_item_invalid_parameter_value_description import (
        FourHundredDetailsItemInvalidParameterValueDescription,
    )
    from .four_hundred_details_item_invalid_string_length import FourHundredDetailsItemInvalidStringLength
    from .four_hundred_details_item_invalid_string_length_description import (
        FourHundredDetailsItemInvalidStringLengthDescription,
    )
    from .four_hundred_one import FourHundredOne
    from .four_hundred_one_details_item import FourHundredOneDetailsItem
    from .four_hundred_one_details_item_description import FourHundredOneDetailsItemDescription
    from .four_hundred_one_details_item_issue import FourHundredOneDetailsItemIssue
    from .four_hundred_three import FourHundredThree
    from .four_hundred_three_details_item import FourHundredThreeDetailsItem
    from .four_hundred_three_details_item_description import FourHundredThreeDetailsItemDescription
    from .four_hundred_three_details_item_issue import FourHundredThreeDetailsItemIssue
    from .four_hundred_twenty_two import FourHundredTwentyTwo
    from .four_hundred_twenty_two_details_item import (
        FourHundredTwentyTwoDetailsItem,
        FourHundredTwentyTwoDetailsItem_AccountStatusError,
        FourHundredTwentyTwoDetailsItem_ProductPpcpUnauthorized,
        FourHundredTwentyTwoDetailsItem_UserNotFound,
    )
    from .four_hundred_twenty_two_details_item_account_status_error import (
        FourHundredTwentyTwoDetailsItemAccountStatusError,
    )
    from .four_hundred_twenty_two_details_item_product_ppcp_unauthorized import (
        FourHundredTwentyTwoDetailsItemProductPpcpUnauthorized,
    )
    from .four_hundred_twenty_two_details_item_product_ppcp_unauthorized_description import (
        FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription,
    )
    from .four_hundred_twenty_two_details_item_user_not_found import FourHundredTwentyTwoDetailsItemUserNotFound
    from .four_hundred_twenty_two_details_item_user_not_found_description import (
        FourHundredTwentyTwoDetailsItemUserNotFoundDescription,
    )
    from .identifier import Identifier
    from .identifier_list import IdentifierList
    from .identifier_type import IdentifierType
    from .individual_beneficial_owner import IndividualBeneficialOwner
    from .individual_beneficial_owner_list import IndividualBeneficialOwnerList
    from .individual_owner import IndividualOwner
    from .individual_owner_list import IndividualOwnerList
    from .individual_owner_type import IndividualOwnerType
    from .integration_details import IntegrationDetails
    from .labels import Labels
    from .labels_list import LabelsList
    from .language import Language
    from .legal_consent import LegalConsent
    from .legal_consent_list import LegalConsentList
    from .legal_consent_type import LegalConsentType
    from .link_description import LinkDescription
    from .link_description_list import LinkDescriptionList
    from .link_description_method import LinkDescriptionMethod
    from .mandate import Mandate
    from .money import Money
    from .name import Name
    from .oauth_scope import OauthScope
    from .offline_onboarding_preference import OfflineOnboardingPreference
    from .operation import Operation
    from .operation_list import OperationList
    from .operation_operation import OperationOperation
    from .partner_config_override import PartnerConfigOverride
    from .payout_attributes import PayoutAttributes
    from .percentage import Percentage
    from .person import Person
    from .person_address_detail import PersonAddressDetail
    from .person_address_detail_list import PersonAddressDetailList
    from .person_address_type import PersonAddressType
    from .person_document import PersonDocument
    from .person_document_list import PersonDocumentList
    from .person_document_type import PersonDocumentType
    from .person_name import PersonName
    from .person_name_list import PersonNameList
    from .person_name_type import PersonNameType
    from .person_phone_detail import PersonPhoneDetail
    from .person_phone_detail_list import PersonPhoneDetailList
    from .phone import Phone
    from .phone_type import PhoneType
    from .product import Product
    from .product_list import ProductList
    from .purpose_code_enum import PurposeCodeEnum
    from .referral_data import ReferralData
    from .referral_data_response import ReferralDataResponse
    from .referral_data_response_definitions_link_description_list import (
        ReferralDataResponseDefinitionsLinkDescriptionList,
    )
    from .rest_api_integration import RestApiIntegration
    from .rest_api_integration_integration_method import RestApiIntegrationIntegrationMethod
    from .rest_api_integration_integration_type import RestApiIntegrationIntegrationType
    from .rest_api_integration_rest_endpoint_features_enum_list import RestApiIntegrationRestEndpointFeaturesEnumList
    from .rest_endpoint_features_enum import RestEndpointFeaturesEnum
    from .rest_endpoint_features_enum_list import RestEndpointFeaturesEnumList
    from .signup_mode import SignupMode
    from .third_party_details import ThirdPartyDetails
    from .transfer_method import TransferMethod
    from .transfer_method_list import TransferMethodList
    from .transfer_method_transfer_method_type import TransferMethodTransferMethodType
    from .unauthorized_error_body import UnauthorizedErrorBody
    from .unprocessable_entity_error_body import UnprocessableEntityErrorBody
_dynamic_imports: typing.Dict[str, str] = {
    "Account": ".account",
    "AddressDetails": ".address_details",
    "AddressPortable": ".address_portable",
    "BadRequestErrorBody": ".bad_request_error_body",
    "Bank": ".bank",
    "BankAccountType": ".bank_account_type",
    "BankBranchLocation": ".bank_branch_location",
    "BankList": ".bank_list",
    "BeneficialOwners": ".beneficial_owners",
    "BillingAgreement": ".billing_agreement",
    "BillingExperiencePreference": ".billing_experience_preference",
    "BirthDetails": ".birth_details",
    "Business": ".business",
    "BusinessAddressDetail": ".business_address_detail",
    "BusinessAddressDetailList": ".business_address_detail_list",
    "BusinessAddressType": ".business_address_type",
    "BusinessBeneficialOwner": ".business_beneficial_owner",
    "BusinessBeneficialOwnerList": ".business_beneficial_owner_list",
    "BusinessBusinessIncorporation": ".business_business_incorporation",
    "BusinessDocument": ".business_document",
    "BusinessDocumentList": ".business_document_list",
    "BusinessDocumentType": ".business_document_type",
    "BusinessEntity": ".business_entity",
    "BusinessIndustry": ".business_industry",
    "BusinessName": ".business_name",
    "BusinessNameDetail": ".business_name_detail",
    "BusinessNameDetailList": ".business_name_detail_list",
    "BusinessNameType": ".business_name_type",
    "BusinessPhoneDetail": ".business_phone_detail",
    "BusinessPhoneDetailList": ".business_phone_detail_list",
    "BusinessPhoneType": ".business_phone_type",
    "BusinessSubType": ".business_sub_type",
    "BusinessType": ".business_type",
    "BusinessTypeInfo": ".business_type_info",
    "Capabilities": ".capabilities",
    "CapabilitiesList": ".capabilities_list",
    "ClassicApiIntegration": ".classic_api_integration",
    "CountryCode": ".country_code",
    "CountryCode2": ".country_code2",
    "CountryTransferMethodCurrencySelection": ".country_transfer_method_currency_selection",
    "CountryTransferMethodCurrencySelectionList": ".country_transfer_method_currency_selection_list",
    "CreateReferralDataResponse": ".create_referral_data_response",
    "CurrencyCode": ".currency_code",
    "CurrencyCode2": ".currency_code2",
    "CurrencyCodeList": ".currency_code_list",
    "CurrencyRange": ".currency_range",
    "DateNoTime": ".date_no_time",
    "DateTime": ".date_time",
    "DefinitionsLinkDescriptionList": ".definitions_link_description_list",
    "DependentProcess": ".dependent_process",
    "DependentProcessList": ".dependent_process_list",
    "Document": ".document",
    "Email": ".email",
    "EmailAddress": ".email_address",
    "EmailList": ".email_list",
    "EmailType": ".email_type",
    "Error400": ".error400",
    "Error400Message": ".error400message",
    "Error400Name": ".error400name",
    "Error401": ".error401",
    "Error401Message": ".error401message",
    "Error401Name": ".error401name",
    "Error403": ".error403",
    "Error403Message": ".error403message",
    "Error403Name": ".error403name",
    "Error404": ".error404",
    "Error404Message": ".error404message",
    "Error409": ".error409",
    "Error409Message": ".error409message",
    "Error415": ".error415",
    "Error415Message": ".error415message",
    "Error422": ".error422",
    "Error422Message": ".error422message",
    "Error422Name": ".error422name",
    "Error500": ".error500",
    "Error500Message": ".error500message",
    "Error500Name": ".error500name",
    "Error503": ".error503",
    "Error503Message": ".error503message",
    "ErrorDefault": ".error_default",
    "ErrorDefault_AuthenticationFailure": ".error_default",
    "ErrorDefault_InternalServerError": ".error_default",
    "ErrorDefault_InvalidRequest": ".error_default",
    "ErrorDefault_NotAuthorized": ".error_default",
    "ErrorDefault_ResourceConflict": ".error_default",
    "ErrorDefault_ResourceNotFound": ".error_default",
    "ErrorDefault_ServiceUnavailable": ".error_default",
    "ErrorDefault_UnprocessableEntity": ".error_default",
    "ErrorDefault_UnsupportedMediaType": ".error_default",
    "ErrorDetails": ".error_details",
    "ErrorLinkDescription": ".error_link_description",
    "ErrorLinkDescriptionMethod": ".error_link_description_method",
    "ErrorLocation": ".error_location",
    "FileReference": ".file_reference",
    "FileReferenceList": ".file_reference_list",
    "FinancialInstruments": ".financial_instruments",
    "FirstPartyDetails": ".first_party_details",
    "ForbiddenErrorBody": ".forbidden_error_body",
    "FourHundred": ".four_hundred",
    "FourHundredDetailsItem": ".four_hundred_details_item",
    "FourHundredDetailsItemInvalidArrayLength": ".four_hundred_details_item_invalid_array_length",
    "FourHundredDetailsItemInvalidArrayLengthDescription": ".four_hundred_details_item_invalid_array_length_description",
    "FourHundredDetailsItemInvalidParameterSyntax": ".four_hundred_details_item_invalid_parameter_syntax",
    "FourHundredDetailsItemInvalidParameterSyntaxDescription": ".four_hundred_details_item_invalid_parameter_syntax_description",
    "FourHundredDetailsItemInvalidParameterValue": ".four_hundred_details_item_invalid_parameter_value",
    "FourHundredDetailsItemInvalidParameterValueDescription": ".four_hundred_details_item_invalid_parameter_value_description",
    "FourHundredDetailsItemInvalidStringLength": ".four_hundred_details_item_invalid_string_length",
    "FourHundredDetailsItemInvalidStringLengthDescription": ".four_hundred_details_item_invalid_string_length_description",
    "FourHundredDetailsItem_InvalidArrayLength": ".four_hundred_details_item",
    "FourHundredDetailsItem_InvalidParameterSyntax": ".four_hundred_details_item",
    "FourHundredDetailsItem_InvalidParameterValue": ".four_hundred_details_item",
    "FourHundredDetailsItem_InvalidStringLength": ".four_hundred_details_item",
    "FourHundredOne": ".four_hundred_one",
    "FourHundredOneDetailsItem": ".four_hundred_one_details_item",
    "FourHundredOneDetailsItemDescription": ".four_hundred_one_details_item_description",
    "FourHundredOneDetailsItemIssue": ".four_hundred_one_details_item_issue",
    "FourHundredThree": ".four_hundred_three",
    "FourHundredThreeDetailsItem": ".four_hundred_three_details_item",
    "FourHundredThreeDetailsItemDescription": ".four_hundred_three_details_item_description",
    "FourHundredThreeDetailsItemIssue": ".four_hundred_three_details_item_issue",
    "FourHundredTwentyTwo": ".four_hundred_twenty_two",
    "FourHundredTwentyTwoDetailsItem": ".four_hundred_twenty_two_details_item",
    "FourHundredTwentyTwoDetailsItemAccountStatusError": ".four_hundred_twenty_two_details_item_account_status_error",
    "FourHundredTwentyTwoDetailsItemProductPpcpUnauthorized": ".four_hundred_twenty_two_details_item_product_ppcp_unauthorized",
    "FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription": ".four_hundred_twenty_two_details_item_product_ppcp_unauthorized_description",
    "FourHundredTwentyTwoDetailsItemUserNotFound": ".four_hundred_twenty_two_details_item_user_not_found",
    "FourHundredTwentyTwoDetailsItemUserNotFoundDescription": ".four_hundred_twenty_two_details_item_user_not_found_description",
    "FourHundredTwentyTwoDetailsItem_AccountStatusError": ".four_hundred_twenty_two_details_item",
    "FourHundredTwentyTwoDetailsItem_ProductPpcpUnauthorized": ".four_hundred_twenty_two_details_item",
    "FourHundredTwentyTwoDetailsItem_UserNotFound": ".four_hundred_twenty_two_details_item",
    "Identifier": ".identifier",
    "IdentifierList": ".identifier_list",
    "IdentifierType": ".identifier_type",
    "IndividualBeneficialOwner": ".individual_beneficial_owner",
    "IndividualBeneficialOwnerList": ".individual_beneficial_owner_list",
    "IndividualOwner": ".individual_owner",
    "IndividualOwnerList": ".individual_owner_list",
    "IndividualOwnerType": ".individual_owner_type",
    "IntegrationDetails": ".integration_details",
    "Labels": ".labels",
    "LabelsList": ".labels_list",
    "Language": ".language",
    "LegalConsent": ".legal_consent",
    "LegalConsentList": ".legal_consent_list",
    "LegalConsentType": ".legal_consent_type",
    "LinkDescription": ".link_description",
    "LinkDescriptionList": ".link_description_list",
    "LinkDescriptionMethod": ".link_description_method",
    "Mandate": ".mandate",
    "Money": ".money",
    "Name": ".name",
    "OauthScope": ".oauth_scope",
    "OfflineOnboardingPreference": ".offline_onboarding_preference",
    "Operation": ".operation",
    "OperationList": ".operation_list",
    "OperationOperation": ".operation_operation",
    "PartnerConfigOverride": ".partner_config_override",
    "PayoutAttributes": ".payout_attributes",
    "Percentage": ".percentage",
    "Person": ".person",
    "PersonAddressDetail": ".person_address_detail",
    "PersonAddressDetailList": ".person_address_detail_list",
    "PersonAddressType": ".person_address_type",
    "PersonDocument": ".person_document",
    "PersonDocumentList": ".person_document_list",
    "PersonDocumentType": ".person_document_type",
    "PersonName": ".person_name",
    "PersonNameList": ".person_name_list",
    "PersonNameType": ".person_name_type",
    "PersonPhoneDetail": ".person_phone_detail",
    "PersonPhoneDetailList": ".person_phone_detail_list",
    "Phone": ".phone",
    "PhoneType": ".phone_type",
    "Product": ".product",
    "ProductList": ".product_list",
    "PurposeCodeEnum": ".purpose_code_enum",
    "ReferralData": ".referral_data",
    "ReferralDataResponse": ".referral_data_response",
    "ReferralDataResponseDefinitionsLinkDescriptionList": ".referral_data_response_definitions_link_description_list",
    "RestApiIntegration": ".rest_api_integration",
    "RestApiIntegrationIntegrationMethod": ".rest_api_integration_integration_method",
    "RestApiIntegrationIntegrationType": ".rest_api_integration_integration_type",
    "RestApiIntegrationRestEndpointFeaturesEnumList": ".rest_api_integration_rest_endpoint_features_enum_list",
    "RestEndpointFeaturesEnum": ".rest_endpoint_features_enum",
    "RestEndpointFeaturesEnumList": ".rest_endpoint_features_enum_list",
    "SignupMode": ".signup_mode",
    "ThirdPartyDetails": ".third_party_details",
    "TransferMethod": ".transfer_method",
    "TransferMethodList": ".transfer_method_list",
    "TransferMethodTransferMethodType": ".transfer_method_transfer_method_type",
    "UnauthorizedErrorBody": ".unauthorized_error_body",
    "UnprocessableEntityErrorBody": ".unprocessable_entity_error_body",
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
    "Account",
    "AddressDetails",
    "AddressPortable",
    "BadRequestErrorBody",
    "Bank",
    "BankAccountType",
    "BankBranchLocation",
    "BankList",
    "BeneficialOwners",
    "BillingAgreement",
    "BillingExperiencePreference",
    "BirthDetails",
    "Business",
    "BusinessAddressDetail",
    "BusinessAddressDetailList",
    "BusinessAddressType",
    "BusinessBeneficialOwner",
    "BusinessBeneficialOwnerList",
    "BusinessBusinessIncorporation",
    "BusinessDocument",
    "BusinessDocumentList",
    "BusinessDocumentType",
    "BusinessEntity",
    "BusinessIndustry",
    "BusinessName",
    "BusinessNameDetail",
    "BusinessNameDetailList",
    "BusinessNameType",
    "BusinessPhoneDetail",
    "BusinessPhoneDetailList",
    "BusinessPhoneType",
    "BusinessSubType",
    "BusinessType",
    "BusinessTypeInfo",
    "Capabilities",
    "CapabilitiesList",
    "ClassicApiIntegration",
    "CountryCode",
    "CountryCode2",
    "CountryTransferMethodCurrencySelection",
    "CountryTransferMethodCurrencySelectionList",
    "CreateReferralDataResponse",
    "CurrencyCode",
    "CurrencyCode2",
    "CurrencyCodeList",
    "CurrencyRange",
    "DateNoTime",
    "DateTime",
    "DefinitionsLinkDescriptionList",
    "DependentProcess",
    "DependentProcessList",
    "Document",
    "Email",
    "EmailAddress",
    "EmailList",
    "EmailType",
    "Error400",
    "Error400Message",
    "Error400Name",
    "Error401",
    "Error401Message",
    "Error401Name",
    "Error403",
    "Error403Message",
    "Error403Name",
    "Error404",
    "Error404Message",
    "Error409",
    "Error409Message",
    "Error415",
    "Error415Message",
    "Error422",
    "Error422Message",
    "Error422Name",
    "Error500",
    "Error500Message",
    "Error500Name",
    "Error503",
    "Error503Message",
    "ErrorDefault",
    "ErrorDefault_AuthenticationFailure",
    "ErrorDefault_InternalServerError",
    "ErrorDefault_InvalidRequest",
    "ErrorDefault_NotAuthorized",
    "ErrorDefault_ResourceConflict",
    "ErrorDefault_ResourceNotFound",
    "ErrorDefault_ServiceUnavailable",
    "ErrorDefault_UnprocessableEntity",
    "ErrorDefault_UnsupportedMediaType",
    "ErrorDetails",
    "ErrorLinkDescription",
    "ErrorLinkDescriptionMethod",
    "ErrorLocation",
    "FileReference",
    "FileReferenceList",
    "FinancialInstruments",
    "FirstPartyDetails",
    "ForbiddenErrorBody",
    "FourHundred",
    "FourHundredDetailsItem",
    "FourHundredDetailsItemInvalidArrayLength",
    "FourHundredDetailsItemInvalidArrayLengthDescription",
    "FourHundredDetailsItemInvalidParameterSyntax",
    "FourHundredDetailsItemInvalidParameterSyntaxDescription",
    "FourHundredDetailsItemInvalidParameterValue",
    "FourHundredDetailsItemInvalidParameterValueDescription",
    "FourHundredDetailsItemInvalidStringLength",
    "FourHundredDetailsItemInvalidStringLengthDescription",
    "FourHundredDetailsItem_InvalidArrayLength",
    "FourHundredDetailsItem_InvalidParameterSyntax",
    "FourHundredDetailsItem_InvalidParameterValue",
    "FourHundredDetailsItem_InvalidStringLength",
    "FourHundredOne",
    "FourHundredOneDetailsItem",
    "FourHundredOneDetailsItemDescription",
    "FourHundredOneDetailsItemIssue",
    "FourHundredThree",
    "FourHundredThreeDetailsItem",
    "FourHundredThreeDetailsItemDescription",
    "FourHundredThreeDetailsItemIssue",
    "FourHundredTwentyTwo",
    "FourHundredTwentyTwoDetailsItem",
    "FourHundredTwentyTwoDetailsItemAccountStatusError",
    "FourHundredTwentyTwoDetailsItemProductPpcpUnauthorized",
    "FourHundredTwentyTwoDetailsItemProductPpcpUnauthorizedDescription",
    "FourHundredTwentyTwoDetailsItemUserNotFound",
    "FourHundredTwentyTwoDetailsItemUserNotFoundDescription",
    "FourHundredTwentyTwoDetailsItem_AccountStatusError",
    "FourHundredTwentyTwoDetailsItem_ProductPpcpUnauthorized",
    "FourHundredTwentyTwoDetailsItem_UserNotFound",
    "Identifier",
    "IdentifierList",
    "IdentifierType",
    "IndividualBeneficialOwner",
    "IndividualBeneficialOwnerList",
    "IndividualOwner",
    "IndividualOwnerList",
    "IndividualOwnerType",
    "IntegrationDetails",
    "Labels",
    "LabelsList",
    "Language",
    "LegalConsent",
    "LegalConsentList",
    "LegalConsentType",
    "LinkDescription",
    "LinkDescriptionList",
    "LinkDescriptionMethod",
    "Mandate",
    "Money",
    "Name",
    "OauthScope",
    "OfflineOnboardingPreference",
    "Operation",
    "OperationList",
    "OperationOperation",
    "PartnerConfigOverride",
    "PayoutAttributes",
    "Percentage",
    "Person",
    "PersonAddressDetail",
    "PersonAddressDetailList",
    "PersonAddressType",
    "PersonDocument",
    "PersonDocumentList",
    "PersonDocumentType",
    "PersonName",
    "PersonNameList",
    "PersonNameType",
    "PersonPhoneDetail",
    "PersonPhoneDetailList",
    "Phone",
    "PhoneType",
    "Product",
    "ProductList",
    "PurposeCodeEnum",
    "ReferralData",
    "ReferralDataResponse",
    "ReferralDataResponseDefinitionsLinkDescriptionList",
    "RestApiIntegration",
    "RestApiIntegrationIntegrationMethod",
    "RestApiIntegrationIntegrationType",
    "RestApiIntegrationRestEndpointFeaturesEnumList",
    "RestEndpointFeaturesEnum",
    "RestEndpointFeaturesEnumList",
    "SignupMode",
    "ThirdPartyDetails",
    "TransferMethod",
    "TransferMethodList",
    "TransferMethodTransferMethodType",
    "UnauthorizedErrorBody",
    "UnprocessableEntityErrorBody",
]
