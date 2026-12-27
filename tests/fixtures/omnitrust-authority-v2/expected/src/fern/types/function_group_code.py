

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FunctionGroupCode(enum.StrEnum):
    CREDENTIAL_PROVIDER = "credentialProvider"
    LEGACY_AUTHORITY_PROVIDER = "legacyAuthorityProvider"
    AUTHORITY_PROVIDER = "authorityProvider"
    DISCOVERY_PROVIDER = "discoveryProvider"
    ENTITY_PROVIDER = "entityProvider"
    COMPLIANCE_PROVIDER = "complianceProvider"
    COMPLIANCE_PROVIDER_V2 = "complianceProviderV2"
    CRYPTOGRAPHY_PROVIDER = "cryptographyProvider"
    NOTIFICATION_PROVIDER = "notificationProvider"

    def visit(
        self,
        credential_provider: typing.Callable[[], T_Result],
        legacy_authority_provider: typing.Callable[[], T_Result],
        authority_provider: typing.Callable[[], T_Result],
        discovery_provider: typing.Callable[[], T_Result],
        entity_provider: typing.Callable[[], T_Result],
        compliance_provider: typing.Callable[[], T_Result],
        compliance_provider_v2: typing.Callable[[], T_Result],
        cryptography_provider: typing.Callable[[], T_Result],
        notification_provider: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FunctionGroupCode.CREDENTIAL_PROVIDER:
            return credential_provider()
        if self is FunctionGroupCode.LEGACY_AUTHORITY_PROVIDER:
            return legacy_authority_provider()
        if self is FunctionGroupCode.AUTHORITY_PROVIDER:
            return authority_provider()
        if self is FunctionGroupCode.DISCOVERY_PROVIDER:
            return discovery_provider()
        if self is FunctionGroupCode.ENTITY_PROVIDER:
            return entity_provider()
        if self is FunctionGroupCode.COMPLIANCE_PROVIDER:
            return compliance_provider()
        if self is FunctionGroupCode.COMPLIANCE_PROVIDER_V2:
            return compliance_provider_v2()
        if self is FunctionGroupCode.CRYPTOGRAPHY_PROVIDER:
            return cryptography_provider()
        if self is FunctionGroupCode.NOTIFICATION_PROVIDER:
            return notification_provider()
