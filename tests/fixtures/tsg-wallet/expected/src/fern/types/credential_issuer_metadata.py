

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .batch_credential_issuance import BatchCredentialIssuance
from .credential_configuration import CredentialConfiguration
from .credential_request_encryption import CredentialRequestEncryption
from .credential_response_encryption import CredentialResponseEncryption
from .logo_display import LogoDisplay


class CredentialIssuerMetadata(UniversalBaseModel):
    credential_issuer: str
    authorization_servers: typing.Optional[typing.List[str]] = None
    token_endpoint: typing.Optional[str] = None
    credential_endpoint: str
    nonce_endpoint: typing.Optional[str] = None
    deferred_credential_endpoint: typing.Optional[str] = None
    notification_endpoint: typing.Optional[str] = None
    credential_request_encryption: typing.Optional[CredentialRequestEncryption] = None
    credential_response_encryption: typing.Optional[CredentialResponseEncryption] = None
    batch_credential_issuance: typing.Optional[BatchCredentialIssuance] = None
    display: typing.Optional[typing.List[LogoDisplay]] = None
    credential_configurations_supported: typing.Dict[str, CredentialConfiguration]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
