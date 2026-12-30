



import typing
from importlib import import_module

if typing.TYPE_CHECKING:
    from .actor_token import ActorToken
    from .actor_token_object import ActorTokenObject
    from .actor_token_status import ActorTokenStatus
    from .admin import Admin
    from .admin_status import AdminStatus
    from .admin_strategy import AdminStrategy
    from .allowlist_blocklist_list_allowed_identifiers_response import AllowlistBlocklistListAllowedIdentifiersResponse
    from .allowlist_identifier import AllowlistIdentifier
    from .allowlist_identifier_identifier_type import AllowlistIdentifierIdentifierType
    from .allowlist_identifier_object import AllowlistIdentifierObject
    from .beta_features_update_instance_settings_response import BetaFeaturesUpdateInstanceSettingsResponse
    from .beta_features_update_instance_settings_response_object import BetaFeaturesUpdateInstanceSettingsResponseObject
    from .blocklist_identifier import BlocklistIdentifier
    from .blocklist_identifier_identifier_type import BlocklistIdentifierIdentifierType
    from .blocklist_identifier_object import BlocklistIdentifierObject
    from .blocklist_identifiers import BlocklistIdentifiers
    from .c_name_target import CNameTarget
    from .clerk_error import ClerkError
    from .clerk_errors import ClerkErrors
    from .client import Client
    from .client_object import ClientObject
    from .clients_list_sorted_by_creation_date_response import ClientsListSortedByCreationDateResponse
    from .deleted_object import DeletedObject
    from .domain import Domain
    from .domain_object import DomainObject
    from .domains import Domains
    from .email_address import EmailAddress
    from .email_address_object import EmailAddressObject
    from .email_address_verification import EmailAddressVerification
    from .email_sms_templates_list_sorted_by_position_response import EmailSmsTemplatesListSortedByPositionResponse
    from .email_sms_templates_preview_template_response import EmailSmsTemplatesPreviewTemplateResponse
    from .identification_link import IdentificationLink
    from .identification_link_type import IdentificationLinkType
    from .instance_restrictions import InstanceRestrictions
    from .instance_restrictions_object import InstanceRestrictionsObject
    from .invitation import Invitation
    from .invitation_object import InvitationObject
    from .invitation_status import InvitationStatus
    from .invitations_list_all_non_revoked_response import InvitationsListAllNonRevokedResponse
    from .invitations_revoke_invitation_response import InvitationsRevokeInvitationResponse
    from .invitations_revoke_invitation_response_status import InvitationsRevokeInvitationResponseStatus
    from .jwt_template import JwtTemplate
    from .jwt_template_object import JwtTemplateObject
    from .jwt_templates_list_all_templates_response import JwtTemplatesListAllTemplatesResponse
    from .o_auth_application import OAuthApplication
    from .o_auth_application_object import OAuthApplicationObject
    from .o_auth_application_with_secret import OAuthApplicationWithSecret
    from .o_auth_applications import OAuthApplications
    from .oauth import Oauth
    from .oauth_status import OauthStatus
    from .oauth_strategy import OauthStrategy
    from .organization import Organization
    from .organization_invitation import OrganizationInvitation
    from .organization_invitation_object import OrganizationInvitationObject
    from .organization_invitations import OrganizationInvitations
    from .organization_invitations_bulk_create_and_send_request import OrganizationInvitationsBulkCreateAndSendRequest
    from .organization_invitations_bulk_create_and_send_request_item import (
        OrganizationInvitationsBulkCreateAndSendRequestItem,
    )
    from .organization_membership import OrganizationMembership
    from .organization_membership_object import OrganizationMembershipObject
    from .organization_membership_public_user_data import OrganizationMembershipPublicUserData
    from .organization_memberships import OrganizationMemberships
    from .organization_object import OrganizationObject
    from .organization_settings import OrganizationSettings
    from .organization_settings_domains_enrollment_modes_item import OrganizationSettingsDomainsEnrollmentModesItem
    from .organization_settings_object import OrganizationSettingsObject
    from .organization_with_logo import OrganizationWithLogo
    from .organizations import Organizations
    from .otp import Otp
    from .otp_status import OtpStatus
    from .otp_strategy import OtpStrategy
    from .passkey import Passkey
    from .passkey_nonce import PasskeyNonce
    from .passkey_status import PasskeyStatus
    from .passkey_strategy import PasskeyStrategy
    from .phone_number import PhoneNumber
    from .phone_number_object import PhoneNumberObject
    from .phone_number_verification import PhoneNumberVerification
    from .proxy_check import ProxyCheck
    from .proxy_check_object import ProxyCheckObject
    from .redirect_ur_ls_list_all_response import RedirectUrLsListAllResponse
    from .redirect_url import RedirectUrl
    from .redirect_url_object import RedirectUrlObject
    from .saml import Saml
    from .saml_account import SamlAccount
    from .saml_account_object import SamlAccountObject
    from .saml_account_verification import (
        SamlAccountVerification,
        SamlAccountVerification_Saml,
        SamlAccountVerification_Ticket,
    )
    from .saml_connection import SamlConnection
    from .saml_connection_attribute_mapping import SamlConnectionAttributeMapping
    from .saml_connection_object import SamlConnectionObject
    from .saml_connections import SamlConnections
    from .saml_status import SamlStatus
    from .schemas_passkey import SchemasPasskey
    from .schemas_passkey_object import SchemasPasskeyObject
    from .session import Session
    from .session_object import SessionObject
    from .session_status import SessionStatus
    from .sessions_create_session_token_from_template_response import SessionsCreateSessionTokenFromTemplateResponse
    from .sessions_create_session_token_from_template_response_object import (
        SessionsCreateSessionTokenFromTemplateResponseObject,
    )
    from .sessions_list_sorted_by_creation_date_response import SessionsListSortedByCreationDateResponse
    from .sign_in_token import SignInToken
    from .sign_in_token_object import SignInTokenObject
    from .sign_in_token_status import SignInTokenStatus
    from .sign_up import SignUp
    from .sign_up_object import SignUpObject
    from .sign_up_status import SignUpStatus
    from .svix_url import SvixUrl
    from .template import Template
    from .template_object import TemplateObject
    from .ticket import Ticket
    from .ticket_status import TicketStatus
    from .total_count import TotalCount
    from .total_count_object import TotalCountObject
    from .user import User
    from .user_object import UserObject
    from .users_disable_mfa_response import UsersDisableMfaResponse
    from .users_get_o_auth_access_token_response import UsersGetOAuthAccessTokenResponse
    from .users_get_o_auth_access_token_response_item import UsersGetOAuthAccessTokenResponseItem
    from .users_list_sorted_by_creation_date_response import UsersListSortedByCreationDateResponse
    from .users_verify_password_response import UsersVerifyPasswordResponse
    from .users_verify_totp_response import UsersVerifyTotpResponse
    from .users_verify_totp_response_code_type import UsersVerifyTotpResponseCodeType
    from .web3signature import Web3Signature
    from .web3signature_nonce import Web3SignatureNonce
    from .web3signature_status import Web3SignatureStatus
    from .web3wallet import Web3Wallet
    from .web3wallet_object import Web3WalletObject
    from .web3wallet_verification import (
        Web3WalletVerification,
        Web3WalletVerification_Admin,
        Web3WalletVerification_Web3MetamaskSignature,
    )
_dynamic_imports: typing.Dict[str, str] = {
    "ActorToken": ".actor_token",
    "ActorTokenObject": ".actor_token_object",
    "ActorTokenStatus": ".actor_token_status",
    "Admin": ".admin",
    "AdminStatus": ".admin_status",
    "AdminStrategy": ".admin_strategy",
    "AllowlistBlocklistListAllowedIdentifiersResponse": ".allowlist_blocklist_list_allowed_identifiers_response",
    "AllowlistIdentifier": ".allowlist_identifier",
    "AllowlistIdentifierIdentifierType": ".allowlist_identifier_identifier_type",
    "AllowlistIdentifierObject": ".allowlist_identifier_object",
    "BetaFeaturesUpdateInstanceSettingsResponse": ".beta_features_update_instance_settings_response",
    "BetaFeaturesUpdateInstanceSettingsResponseObject": ".beta_features_update_instance_settings_response_object",
    "BlocklistIdentifier": ".blocklist_identifier",
    "BlocklistIdentifierIdentifierType": ".blocklist_identifier_identifier_type",
    "BlocklistIdentifierObject": ".blocklist_identifier_object",
    "BlocklistIdentifiers": ".blocklist_identifiers",
    "CNameTarget": ".c_name_target",
    "ClerkError": ".clerk_error",
    "ClerkErrors": ".clerk_errors",
    "Client": ".client",
    "ClientObject": ".client_object",
    "ClientsListSortedByCreationDateResponse": ".clients_list_sorted_by_creation_date_response",
    "DeletedObject": ".deleted_object",
    "Domain": ".domain",
    "DomainObject": ".domain_object",
    "Domains": ".domains",
    "EmailAddress": ".email_address",
    "EmailAddressObject": ".email_address_object",
    "EmailAddressVerification": ".email_address_verification",
    "EmailSmsTemplatesListSortedByPositionResponse": ".email_sms_templates_list_sorted_by_position_response",
    "EmailSmsTemplatesPreviewTemplateResponse": ".email_sms_templates_preview_template_response",
    "IdentificationLink": ".identification_link",
    "IdentificationLinkType": ".identification_link_type",
    "InstanceRestrictions": ".instance_restrictions",
    "InstanceRestrictionsObject": ".instance_restrictions_object",
    "Invitation": ".invitation",
    "InvitationObject": ".invitation_object",
    "InvitationStatus": ".invitation_status",
    "InvitationsListAllNonRevokedResponse": ".invitations_list_all_non_revoked_response",
    "InvitationsRevokeInvitationResponse": ".invitations_revoke_invitation_response",
    "InvitationsRevokeInvitationResponseStatus": ".invitations_revoke_invitation_response_status",
    "JwtTemplate": ".jwt_template",
    "JwtTemplateObject": ".jwt_template_object",
    "JwtTemplatesListAllTemplatesResponse": ".jwt_templates_list_all_templates_response",
    "OAuthApplication": ".o_auth_application",
    "OAuthApplicationObject": ".o_auth_application_object",
    "OAuthApplicationWithSecret": ".o_auth_application_with_secret",
    "OAuthApplications": ".o_auth_applications",
    "Oauth": ".oauth",
    "OauthStatus": ".oauth_status",
    "OauthStrategy": ".oauth_strategy",
    "Organization": ".organization",
    "OrganizationInvitation": ".organization_invitation",
    "OrganizationInvitationObject": ".organization_invitation_object",
    "OrganizationInvitations": ".organization_invitations",
    "OrganizationInvitationsBulkCreateAndSendRequest": ".organization_invitations_bulk_create_and_send_request",
    "OrganizationInvitationsBulkCreateAndSendRequestItem": ".organization_invitations_bulk_create_and_send_request_item",
    "OrganizationMembership": ".organization_membership",
    "OrganizationMembershipObject": ".organization_membership_object",
    "OrganizationMembershipPublicUserData": ".organization_membership_public_user_data",
    "OrganizationMemberships": ".organization_memberships",
    "OrganizationObject": ".organization_object",
    "OrganizationSettings": ".organization_settings",
    "OrganizationSettingsDomainsEnrollmentModesItem": ".organization_settings_domains_enrollment_modes_item",
    "OrganizationSettingsObject": ".organization_settings_object",
    "OrganizationWithLogo": ".organization_with_logo",
    "Organizations": ".organizations",
    "Otp": ".otp",
    "OtpStatus": ".otp_status",
    "OtpStrategy": ".otp_strategy",
    "Passkey": ".passkey",
    "PasskeyNonce": ".passkey_nonce",
    "PasskeyStatus": ".passkey_status",
    "PasskeyStrategy": ".passkey_strategy",
    "PhoneNumber": ".phone_number",
    "PhoneNumberObject": ".phone_number_object",
    "PhoneNumberVerification": ".phone_number_verification",
    "ProxyCheck": ".proxy_check",
    "ProxyCheckObject": ".proxy_check_object",
    "RedirectUrLsListAllResponse": ".redirect_ur_ls_list_all_response",
    "RedirectUrl": ".redirect_url",
    "RedirectUrlObject": ".redirect_url_object",
    "Saml": ".saml",
    "SamlAccount": ".saml_account",
    "SamlAccountObject": ".saml_account_object",
    "SamlAccountVerification": ".saml_account_verification",
    "SamlAccountVerification_Saml": ".saml_account_verification",
    "SamlAccountVerification_Ticket": ".saml_account_verification",
    "SamlConnection": ".saml_connection",
    "SamlConnectionAttributeMapping": ".saml_connection_attribute_mapping",
    "SamlConnectionObject": ".saml_connection_object",
    "SamlConnections": ".saml_connections",
    "SamlStatus": ".saml_status",
    "SchemasPasskey": ".schemas_passkey",
    "SchemasPasskeyObject": ".schemas_passkey_object",
    "Session": ".session",
    "SessionObject": ".session_object",
    "SessionStatus": ".session_status",
    "SessionsCreateSessionTokenFromTemplateResponse": ".sessions_create_session_token_from_template_response",
    "SessionsCreateSessionTokenFromTemplateResponseObject": ".sessions_create_session_token_from_template_response_object",
    "SessionsListSortedByCreationDateResponse": ".sessions_list_sorted_by_creation_date_response",
    "SignInToken": ".sign_in_token",
    "SignInTokenObject": ".sign_in_token_object",
    "SignInTokenStatus": ".sign_in_token_status",
    "SignUp": ".sign_up",
    "SignUpObject": ".sign_up_object",
    "SignUpStatus": ".sign_up_status",
    "SvixUrl": ".svix_url",
    "Template": ".template",
    "TemplateObject": ".template_object",
    "Ticket": ".ticket",
    "TicketStatus": ".ticket_status",
    "TotalCount": ".total_count",
    "TotalCountObject": ".total_count_object",
    "User": ".user",
    "UserObject": ".user_object",
    "UsersDisableMfaResponse": ".users_disable_mfa_response",
    "UsersGetOAuthAccessTokenResponse": ".users_get_o_auth_access_token_response",
    "UsersGetOAuthAccessTokenResponseItem": ".users_get_o_auth_access_token_response_item",
    "UsersListSortedByCreationDateResponse": ".users_list_sorted_by_creation_date_response",
    "UsersVerifyPasswordResponse": ".users_verify_password_response",
    "UsersVerifyTotpResponse": ".users_verify_totp_response",
    "UsersVerifyTotpResponseCodeType": ".users_verify_totp_response_code_type",
    "Web3Signature": ".web3signature",
    "Web3SignatureNonce": ".web3signature_nonce",
    "Web3SignatureStatus": ".web3signature_status",
    "Web3Wallet": ".web3wallet",
    "Web3WalletObject": ".web3wallet_object",
    "Web3WalletVerification": ".web3wallet_verification",
    "Web3WalletVerification_Admin": ".web3wallet_verification",
    "Web3WalletVerification_Web3MetamaskSignature": ".web3wallet_verification",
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
    "ActorToken",
    "ActorTokenObject",
    "ActorTokenStatus",
    "Admin",
    "AdminStatus",
    "AdminStrategy",
    "AllowlistBlocklistListAllowedIdentifiersResponse",
    "AllowlistIdentifier",
    "AllowlistIdentifierIdentifierType",
    "AllowlistIdentifierObject",
    "BetaFeaturesUpdateInstanceSettingsResponse",
    "BetaFeaturesUpdateInstanceSettingsResponseObject",
    "BlocklistIdentifier",
    "BlocklistIdentifierIdentifierType",
    "BlocklistIdentifierObject",
    "BlocklistIdentifiers",
    "CNameTarget",
    "ClerkError",
    "ClerkErrors",
    "Client",
    "ClientObject",
    "ClientsListSortedByCreationDateResponse",
    "DeletedObject",
    "Domain",
    "DomainObject",
    "Domains",
    "EmailAddress",
    "EmailAddressObject",
    "EmailAddressVerification",
    "EmailSmsTemplatesListSortedByPositionResponse",
    "EmailSmsTemplatesPreviewTemplateResponse",
    "IdentificationLink",
    "IdentificationLinkType",
    "InstanceRestrictions",
    "InstanceRestrictionsObject",
    "Invitation",
    "InvitationObject",
    "InvitationStatus",
    "InvitationsListAllNonRevokedResponse",
    "InvitationsRevokeInvitationResponse",
    "InvitationsRevokeInvitationResponseStatus",
    "JwtTemplate",
    "JwtTemplateObject",
    "JwtTemplatesListAllTemplatesResponse",
    "OAuthApplication",
    "OAuthApplicationObject",
    "OAuthApplicationWithSecret",
    "OAuthApplications",
    "Oauth",
    "OauthStatus",
    "OauthStrategy",
    "Organization",
    "OrganizationInvitation",
    "OrganizationInvitationObject",
    "OrganizationInvitations",
    "OrganizationInvitationsBulkCreateAndSendRequest",
    "OrganizationInvitationsBulkCreateAndSendRequestItem",
    "OrganizationMembership",
    "OrganizationMembershipObject",
    "OrganizationMembershipPublicUserData",
    "OrganizationMemberships",
    "OrganizationObject",
    "OrganizationSettings",
    "OrganizationSettingsDomainsEnrollmentModesItem",
    "OrganizationSettingsObject",
    "OrganizationWithLogo",
    "Organizations",
    "Otp",
    "OtpStatus",
    "OtpStrategy",
    "Passkey",
    "PasskeyNonce",
    "PasskeyStatus",
    "PasskeyStrategy",
    "PhoneNumber",
    "PhoneNumberObject",
    "PhoneNumberVerification",
    "ProxyCheck",
    "ProxyCheckObject",
    "RedirectUrLsListAllResponse",
    "RedirectUrl",
    "RedirectUrlObject",
    "Saml",
    "SamlAccount",
    "SamlAccountObject",
    "SamlAccountVerification",
    "SamlAccountVerification_Saml",
    "SamlAccountVerification_Ticket",
    "SamlConnection",
    "SamlConnectionAttributeMapping",
    "SamlConnectionObject",
    "SamlConnections",
    "SamlStatus",
    "SchemasPasskey",
    "SchemasPasskeyObject",
    "Session",
    "SessionObject",
    "SessionStatus",
    "SessionsCreateSessionTokenFromTemplateResponse",
    "SessionsCreateSessionTokenFromTemplateResponseObject",
    "SessionsListSortedByCreationDateResponse",
    "SignInToken",
    "SignInTokenObject",
    "SignInTokenStatus",
    "SignUp",
    "SignUpObject",
    "SignUpStatus",
    "SvixUrl",
    "Template",
    "TemplateObject",
    "Ticket",
    "TicketStatus",
    "TotalCount",
    "TotalCountObject",
    "User",
    "UserObject",
    "UsersDisableMfaResponse",
    "UsersGetOAuthAccessTokenResponse",
    "UsersGetOAuthAccessTokenResponseItem",
    "UsersListSortedByCreationDateResponse",
    "UsersVerifyPasswordResponse",
    "UsersVerifyTotpResponse",
    "UsersVerifyTotpResponseCodeType",
    "Web3Signature",
    "Web3SignatureNonce",
    "Web3SignatureStatus",
    "Web3Wallet",
    "Web3WalletObject",
    "Web3WalletVerification",
    "Web3WalletVerification_Admin",
    "Web3WalletVerification_Web3MetamaskSignature",
]
