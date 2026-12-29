



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .access_token import AccessToken
    from .add_scope import AddScope
    from .attestation_proof import AttestationProof
    from .attestation_proof_proof_type import AttestationProofProofType
    from .authenticated_user import AuthenticatedUser
    from .authorization_code import AuthorizationCode
    from .authorization_detail import AuthorizationDetail
    from .authorized_request_params import AuthorizedRequestParams
    from .base_display import BaseDisplay
    from .batch_credential_issuance import BatchCredentialIssuance
    from .claim_description import ClaimDescription
    from .claims_query import ClaimsQuery
    from .client_info import ClientInfo
    from .constraint import Constraint
    from .constraint_limit_disclosure import ConstraintLimitDisclosure
    from .credential import Credential
    from .credential_config_dto import CredentialConfigDto
    from .credential_config_dto_proof_type import CredentialConfigDtoProofType
    from .credential_configuration import CredentialConfiguration
    from .credential_configuration_format import CredentialConfigurationFormat
    from .credential_configuration_proof_types_supported_value import CredentialConfigurationProofTypesSupportedValue
    from .credential_container import CredentialContainer
    from .credential_context_item import CredentialContextItem
    from .credential_credential_status import CredentialCredentialStatus
    from .credential_credential_subject import CredentialCredentialSubject
    from .credential_definition import CredentialDefinition
    from .credential_issuer_metadata import CredentialIssuerMetadata
    from .credential_item import CredentialItem
    from .credential_item_credential import CredentialItemCredential
    from .credential_meta import CredentialMeta
    from .credential_metadata import CredentialMetadata
    from .credential_object import CredentialObject
    from .credential_offer import CredentialOffer
    from .credential_offer_grants import CredentialOfferGrants
    from .credential_offer_status import CredentialOfferStatus
    from .credential_query import CredentialQuery
    from .credential_query_format import CredentialQueryFormat
    from .credential_request_credential import CredentialRequestCredential
    from .credential_request_encryption import CredentialRequestEncryption
    from .credential_response_encryption import CredentialResponseEncryption
    from .credential_set_query import CredentialSetQuery
    from .credential_status import CredentialStatus
    from .credential_status_status_purpose import CredentialStatusStatusPurpose
    from .credential_status_type import CredentialStatusType
    from .credential_subject import CredentialSubject
    from .credentials_dto import CredentialsDto
    from .data_integrity_proof import DataIntegrityProof
    from .data_integrity_proof_type import DataIntegrityProofType
    from .database_status_dto import DatabaseStatusDto
    from .dcp_credential_status import DcpCredentialStatus
    from .dcp_credential_status_status import DcpCredentialStatusStatus
    from .dcql_query import DcqlQuery
    from .deferred_credential_response import DeferredCredentialResponse
    from .descriptor_map import DescriptorMap
    from .di_vp_proof import DiVpProof
    from .di_vp_proof_proof_type import DiVpProofProofType
    from .did_document_dto import DidDocumentDto
    from .did_document_dto_assertion_method_item import DidDocumentDtoAssertionMethodItem
    from .did_document_dto_authentication_item import DidDocumentDtoAuthenticationItem
    from .did_document_dto_capability_delegation_item import DidDocumentDtoCapabilityDelegationItem
    from .did_document_dto_capability_invocation_item import DidDocumentDtoCapabilityInvocationItem
    from .did_document_dto_context import DidDocumentDtoContext
    from .did_document_dto_controller import DidDocumentDtoController
    from .did_document_dto_key_agreement_item import DidDocumentDtoKeyAgreementItem
    from .did_service_config_dto import DidServiceConfigDto
    from .error_dto import ErrorDto
    from .extended_display import ExtendedDisplay
    from .field import Field
    from .filter import Filter
    from .filter_items import FilterItems
    from .format import Format
    from .image import Image
    from .immediate_credential_response import ImmediateCredentialResponse
    from .input_descriptor import InputDescriptor
    from .issue_configuration_config_dto import IssueConfigurationConfigDto
    from .issue_configuration_dto import IssueConfigurationDto
    from .json_web_key_dto import JsonWebKeyDto
    from .jwt_proof import JwtProof
    from .jwt_proof_proof_type import JwtProofProofType
    from .jwt_vp_claim_format import JwtVpClaimFormat
    from .key_info_dto import KeyInfoDto
    from .key_type import KeyType
    from .logo import Logo
    from .logo_display import LogoDisplay
    from .memory_usage_dto import MemoryUsageDto
    from .nonce_response import NonceResponse
    from .oauth_scope import OauthScope
    from .oid4vp_authorization_response import Oid4VpAuthorizationResponse
    from .partial_type_class import PartialTypeClass
    from .partial_type_class_type import PartialTypeClassType
    from .pre_authorized_code_grant import PreAuthorizedCodeGrant
    from .presentation_definition import PresentationDefinition
    from .presentation_response_message import PresentationResponseMessage
    from .presentation_response_message_presentation_item import PresentationResponseMessagePresentationItem
    from .presentation_submission import PresentationSubmission
    from .proof_document import ProofDocument
    from .runtime_config_dto import RuntimeConfigDto
    from .scope_dto import ScopeDto
    from .service_dto import ServiceDto
    from .service_dto_service_endpoint import ServiceDtoServiceEndpoint
    from .service_unavailable_error_body import ServiceUnavailableErrorBody
    from .service_unavailable_error_body_details_value import ServiceUnavailableErrorBodyDetailsValue
    from .service_unavailable_error_body_error_value import ServiceUnavailableErrorBodyErrorValue
    from .service_unavailable_error_body_info_value import ServiceUnavailableErrorBodyInfoValue
    from .signed_jwt_response import SignedJwtResponse
    from .status_credential_dto import StatusCredentialDto
    from .status_dto import StatusDto
    from .status_issuance_dto import StatusIssuanceDto
    from .status_message import StatusMessage
    from .transaction_code import TransactionCode
    from .trusted_authorities_query import TrustedAuthoritiesQuery
    from .trusted_authorities_query_type import TrustedAuthoritiesQueryType
    from .unauthenticated_user import UnauthenticatedUser
    from .verifiable_credential import VerifiableCredential
    from .verifiable_credential_context_item import VerifiableCredentialContextItem
    from .verifiable_credential_credential_status import VerifiableCredentialCredentialStatus
    from .verifiable_credential_credential_subject import VerifiableCredentialCredentialSubject
    from .verifiable_presentation import VerifiablePresentation
    from .verifiable_presentation_verifiable_credential import VerifiablePresentationVerifiableCredential
    from .verification_method_dto import VerificationMethodDto
    from .verified_credential_status import VerifiedCredentialStatus
    from .verified_credential_status_status_purpose import VerifiedCredentialStatusStatusPurpose
    from .vp_proof import VpProof
    from .vp_token import VpToken
_dynamic_imports: typing.Dict[str, str] = {
    "AccessToken": ".access_token",
    "AddScope": ".add_scope",
    "AttestationProof": ".attestation_proof",
    "AttestationProofProofType": ".attestation_proof_proof_type",
    "AuthenticatedUser": ".authenticated_user",
    "AuthorizationCode": ".authorization_code",
    "AuthorizationDetail": ".authorization_detail",
    "AuthorizedRequestParams": ".authorized_request_params",
    "BaseDisplay": ".base_display",
    "BatchCredentialIssuance": ".batch_credential_issuance",
    "ClaimDescription": ".claim_description",
    "ClaimsQuery": ".claims_query",
    "ClientInfo": ".client_info",
    "Constraint": ".constraint",
    "ConstraintLimitDisclosure": ".constraint_limit_disclosure",
    "Credential": ".credential",
    "CredentialConfigDto": ".credential_config_dto",
    "CredentialConfigDtoProofType": ".credential_config_dto_proof_type",
    "CredentialConfiguration": ".credential_configuration",
    "CredentialConfigurationFormat": ".credential_configuration_format",
    "CredentialConfigurationProofTypesSupportedValue": ".credential_configuration_proof_types_supported_value",
    "CredentialContainer": ".credential_container",
    "CredentialContextItem": ".credential_context_item",
    "CredentialCredentialStatus": ".credential_credential_status",
    "CredentialCredentialSubject": ".credential_credential_subject",
    "CredentialDefinition": ".credential_definition",
    "CredentialIssuerMetadata": ".credential_issuer_metadata",
    "CredentialItem": ".credential_item",
    "CredentialItemCredential": ".credential_item_credential",
    "CredentialMeta": ".credential_meta",
    "CredentialMetadata": ".credential_metadata",
    "CredentialObject": ".credential_object",
    "CredentialOffer": ".credential_offer",
    "CredentialOfferGrants": ".credential_offer_grants",
    "CredentialOfferStatus": ".credential_offer_status",
    "CredentialQuery": ".credential_query",
    "CredentialQueryFormat": ".credential_query_format",
    "CredentialRequestCredential": ".credential_request_credential",
    "CredentialRequestEncryption": ".credential_request_encryption",
    "CredentialResponseEncryption": ".credential_response_encryption",
    "CredentialSetQuery": ".credential_set_query",
    "CredentialStatus": ".credential_status",
    "CredentialStatusStatusPurpose": ".credential_status_status_purpose",
    "CredentialStatusType": ".credential_status_type",
    "CredentialSubject": ".credential_subject",
    "CredentialsDto": ".credentials_dto",
    "DataIntegrityProof": ".data_integrity_proof",
    "DataIntegrityProofType": ".data_integrity_proof_type",
    "DatabaseStatusDto": ".database_status_dto",
    "DcpCredentialStatus": ".dcp_credential_status",
    "DcpCredentialStatusStatus": ".dcp_credential_status_status",
    "DcqlQuery": ".dcql_query",
    "DeferredCredentialResponse": ".deferred_credential_response",
    "DescriptorMap": ".descriptor_map",
    "DiVpProof": ".di_vp_proof",
    "DiVpProofProofType": ".di_vp_proof_proof_type",
    "DidDocumentDto": ".did_document_dto",
    "DidDocumentDtoAssertionMethodItem": ".did_document_dto_assertion_method_item",
    "DidDocumentDtoAuthenticationItem": ".did_document_dto_authentication_item",
    "DidDocumentDtoCapabilityDelegationItem": ".did_document_dto_capability_delegation_item",
    "DidDocumentDtoCapabilityInvocationItem": ".did_document_dto_capability_invocation_item",
    "DidDocumentDtoContext": ".did_document_dto_context",
    "DidDocumentDtoController": ".did_document_dto_controller",
    "DidDocumentDtoKeyAgreementItem": ".did_document_dto_key_agreement_item",
    "DidServiceConfigDto": ".did_service_config_dto",
    "ErrorDto": ".error_dto",
    "ExtendedDisplay": ".extended_display",
    "Field": ".field",
    "Filter": ".filter",
    "FilterItems": ".filter_items",
    "Format": ".format",
    "Image": ".image",
    "ImmediateCredentialResponse": ".immediate_credential_response",
    "InputDescriptor": ".input_descriptor",
    "IssueConfigurationConfigDto": ".issue_configuration_config_dto",
    "IssueConfigurationDto": ".issue_configuration_dto",
    "JsonWebKeyDto": ".json_web_key_dto",
    "JwtProof": ".jwt_proof",
    "JwtProofProofType": ".jwt_proof_proof_type",
    "JwtVpClaimFormat": ".jwt_vp_claim_format",
    "KeyInfoDto": ".key_info_dto",
    "KeyType": ".key_type",
    "Logo": ".logo",
    "LogoDisplay": ".logo_display",
    "MemoryUsageDto": ".memory_usage_dto",
    "NonceResponse": ".nonce_response",
    "OauthScope": ".oauth_scope",
    "Oid4VpAuthorizationResponse": ".oid4vp_authorization_response",
    "PartialTypeClass": ".partial_type_class",
    "PartialTypeClassType": ".partial_type_class_type",
    "PreAuthorizedCodeGrant": ".pre_authorized_code_grant",
    "PresentationDefinition": ".presentation_definition",
    "PresentationResponseMessage": ".presentation_response_message",
    "PresentationResponseMessagePresentationItem": ".presentation_response_message_presentation_item",
    "PresentationSubmission": ".presentation_submission",
    "ProofDocument": ".proof_document",
    "RuntimeConfigDto": ".runtime_config_dto",
    "ScopeDto": ".scope_dto",
    "ServiceDto": ".service_dto",
    "ServiceDtoServiceEndpoint": ".service_dto_service_endpoint",
    "ServiceUnavailableErrorBody": ".service_unavailable_error_body",
    "ServiceUnavailableErrorBodyDetailsValue": ".service_unavailable_error_body_details_value",
    "ServiceUnavailableErrorBodyErrorValue": ".service_unavailable_error_body_error_value",
    "ServiceUnavailableErrorBodyInfoValue": ".service_unavailable_error_body_info_value",
    "SignedJwtResponse": ".signed_jwt_response",
    "StatusCredentialDto": ".status_credential_dto",
    "StatusDto": ".status_dto",
    "StatusIssuanceDto": ".status_issuance_dto",
    "StatusMessage": ".status_message",
    "TransactionCode": ".transaction_code",
    "TrustedAuthoritiesQuery": ".trusted_authorities_query",
    "TrustedAuthoritiesQueryType": ".trusted_authorities_query_type",
    "UnauthenticatedUser": ".unauthenticated_user",
    "VerifiableCredential": ".verifiable_credential",
    "VerifiableCredentialContextItem": ".verifiable_credential_context_item",
    "VerifiableCredentialCredentialStatus": ".verifiable_credential_credential_status",
    "VerifiableCredentialCredentialSubject": ".verifiable_credential_credential_subject",
    "VerifiablePresentation": ".verifiable_presentation",
    "VerifiablePresentationVerifiableCredential": ".verifiable_presentation_verifiable_credential",
    "VerificationMethodDto": ".verification_method_dto",
    "VerifiedCredentialStatus": ".verified_credential_status",
    "VerifiedCredentialStatusStatusPurpose": ".verified_credential_status_status_purpose",
    "VpProof": ".vp_proof",
    "VpToken": ".vp_token",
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
    "AccessToken",
    "AddScope",
    "AttestationProof",
    "AttestationProofProofType",
    "AuthenticatedUser",
    "AuthorizationCode",
    "AuthorizationDetail",
    "AuthorizedRequestParams",
    "BaseDisplay",
    "BatchCredentialIssuance",
    "ClaimDescription",
    "ClaimsQuery",
    "ClientInfo",
    "Constraint",
    "ConstraintLimitDisclosure",
    "Credential",
    "CredentialConfigDto",
    "CredentialConfigDtoProofType",
    "CredentialConfiguration",
    "CredentialConfigurationFormat",
    "CredentialConfigurationProofTypesSupportedValue",
    "CredentialContainer",
    "CredentialContextItem",
    "CredentialCredentialStatus",
    "CredentialCredentialSubject",
    "CredentialDefinition",
    "CredentialIssuerMetadata",
    "CredentialItem",
    "CredentialItemCredential",
    "CredentialMeta",
    "CredentialMetadata",
    "CredentialObject",
    "CredentialOffer",
    "CredentialOfferGrants",
    "CredentialOfferStatus",
    "CredentialQuery",
    "CredentialQueryFormat",
    "CredentialRequestCredential",
    "CredentialRequestEncryption",
    "CredentialResponseEncryption",
    "CredentialSetQuery",
    "CredentialStatus",
    "CredentialStatusStatusPurpose",
    "CredentialStatusType",
    "CredentialSubject",
    "CredentialsDto",
    "DataIntegrityProof",
    "DataIntegrityProofType",
    "DatabaseStatusDto",
    "DcpCredentialStatus",
    "DcpCredentialStatusStatus",
    "DcqlQuery",
    "DeferredCredentialResponse",
    "DescriptorMap",
    "DiVpProof",
    "DiVpProofProofType",
    "DidDocumentDto",
    "DidDocumentDtoAssertionMethodItem",
    "DidDocumentDtoAuthenticationItem",
    "DidDocumentDtoCapabilityDelegationItem",
    "DidDocumentDtoCapabilityInvocationItem",
    "DidDocumentDtoContext",
    "DidDocumentDtoController",
    "DidDocumentDtoKeyAgreementItem",
    "DidServiceConfigDto",
    "ErrorDto",
    "ExtendedDisplay",
    "Field",
    "Filter",
    "FilterItems",
    "Format",
    "Image",
    "ImmediateCredentialResponse",
    "InputDescriptor",
    "IssueConfigurationConfigDto",
    "IssueConfigurationDto",
    "JsonWebKeyDto",
    "JwtProof",
    "JwtProofProofType",
    "JwtVpClaimFormat",
    "KeyInfoDto",
    "KeyType",
    "Logo",
    "LogoDisplay",
    "MemoryUsageDto",
    "NonceResponse",
    "OauthScope",
    "Oid4VpAuthorizationResponse",
    "PartialTypeClass",
    "PartialTypeClassType",
    "PreAuthorizedCodeGrant",
    "PresentationDefinition",
    "PresentationResponseMessage",
    "PresentationResponseMessagePresentationItem",
    "PresentationSubmission",
    "ProofDocument",
    "RuntimeConfigDto",
    "ScopeDto",
    "ServiceDto",
    "ServiceDtoServiceEndpoint",
    "ServiceUnavailableErrorBody",
    "ServiceUnavailableErrorBodyDetailsValue",
    "ServiceUnavailableErrorBodyErrorValue",
    "ServiceUnavailableErrorBodyInfoValue",
    "SignedJwtResponse",
    "StatusCredentialDto",
    "StatusDto",
    "StatusIssuanceDto",
    "StatusMessage",
    "TransactionCode",
    "TrustedAuthoritiesQuery",
    "TrustedAuthoritiesQueryType",
    "UnauthenticatedUser",
    "VerifiableCredential",
    "VerifiableCredentialContextItem",
    "VerifiableCredentialCredentialStatus",
    "VerifiableCredentialCredentialSubject",
    "VerifiablePresentation",
    "VerifiablePresentationVerifiableCredential",
    "VerificationMethodDto",
    "VerifiedCredentialStatus",
    "VerifiedCredentialStatusStatusPurpose",
    "VpProof",
    "VpToken",
]
