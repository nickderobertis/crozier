

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .o_auth_token_endpoint_auth_method import OAuthTokenEndpointAuthMethod


class AdminConfigOAuthDto(UniversalBaseModel):
    account_management_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="accountManagementUrl"),
        pydantic.Field(alias="accountManagementUrl", description="Account management URL"),
    ] = None
    """
    Account management URL
    """

    allow_insecure_requests: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="allowInsecureRequests"),
        pydantic.Field(alias="allowInsecureRequests", description="Allow insecure requests"),
    ]
    """
    Allow insecure requests
    """

    auto_launch: typing_extensions.Annotated[
        bool, FieldMetadata(alias="autoLaunch"), pydantic.Field(alias="autoLaunch", description="Auto launch")
    ]
    """
    Auto launch
    """

    auto_register: typing_extensions.Annotated[
        bool, FieldMetadata(alias="autoRegister"), pydantic.Field(alias="autoRegister", description="Auto register")
    ]
    """
    Auto register
    """

    button_text: typing_extensions.Annotated[
        str, FieldMetadata(alias="buttonText"), pydantic.Field(alias="buttonText", description="Button text")
    ]
    """
    Button text
    """

    client_id: typing_extensions.Annotated[
        str, FieldMetadata(alias="clientId"), pydantic.Field(alias="clientId", description="Client ID")
    ]
    """
    Client ID
    """

    client_secret: typing_extensions.Annotated[
        str, FieldMetadata(alias="clientSecret"), pydantic.Field(alias="clientSecret", description="Client secret")
    ]
    """
    Client secret
    """

    default_storage_quota: typing_extensions.Annotated[
        typing.Optional[int],
        FieldMetadata(alias="defaultStorageQuota"),
        pydantic.Field(alias="defaultStorageQuota", description="Default storage quota"),
    ] = None
    """
    Default storage quota
    """

    enabled: bool = pydantic.Field()
    """
    Enabled
    """

    end_session_endpoint: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="endSessionEndpoint"),
        pydantic.Field(alias="endSessionEndpoint", description="End session endpoint"),
    ]
    """
    End session endpoint
    """

    issuer_url: typing_extensions.Annotated[
        str, FieldMetadata(alias="issuerUrl"), pydantic.Field(alias="issuerUrl", description="Issuer URL")
    ]
    """
    Issuer URL
    """

    mobile_override_enabled: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="mobileOverrideEnabled"),
        pydantic.Field(alias="mobileOverrideEnabled", description="Mobile override enabled"),
    ]
    """
    Mobile override enabled
    """

    mobile_redirect_uri: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="mobileRedirectUri"),
        pydantic.Field(alias="mobileRedirectUri", description="Mobile redirect URI (set to empty string to disable)"),
    ]
    """
    Mobile redirect URI (set to empty string to disable)
    """

    profile_signing_algorithm: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="profileSigningAlgorithm"),
        pydantic.Field(alias="profileSigningAlgorithm", description="Profile signing algorithm"),
    ]
    """
    Profile signing algorithm
    """

    prompt: str = pydantic.Field()
    """
    OAuth prompt parameter (e.g. select_account, login, consent)
    """

    role_claim: typing_extensions.Annotated[
        str, FieldMetadata(alias="roleClaim"), pydantic.Field(alias="roleClaim", description="Role claim")
    ]
    """
    Role claim
    """

    scope: str = pydantic.Field()
    """
    Scope
    """

    signing_algorithm: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="signingAlgorithm"),
        pydantic.Field(alias="signingAlgorithm", description="Signing algorithm"),
    ]
    """
    Signing algorithm
    """

    storage_label_claim: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="storageLabelClaim"),
        pydantic.Field(alias="storageLabelClaim", description="Storage label claim"),
    ]
    """
    Storage label claim
    """

    storage_quota_claim: typing_extensions.Annotated[
        str,
        FieldMetadata(alias="storageQuotaClaim"),
        pydantic.Field(alias="storageQuotaClaim", description="Storage quota claim"),
    ]
    """
    Storage quota claim
    """

    timeout: int = pydantic.Field()
    """
    Timeout
    """

    token_endpoint_auth_method: typing_extensions.Annotated[
        OAuthTokenEndpointAuthMethod,
        FieldMetadata(alias="tokenEndpointAuthMethod"),
        pydantic.Field(alias="tokenEndpointAuthMethod"),
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
