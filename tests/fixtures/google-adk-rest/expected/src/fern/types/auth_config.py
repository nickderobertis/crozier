

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .api_key_config import ApiKeyConfig
from .auth_config_google_service_account_config import AuthConfigGoogleServiceAccountConfig
from .auth_config_http_basic_auth_config import AuthConfigHttpBasicAuthConfig
from .auth_config_oauth_config import AuthConfigOauthConfig
from .auth_config_oidc_config import AuthConfigOidcConfig
from .auth_type import AuthType


class AuthConfig(UniversalBaseModel):
    """
    The authentication config to access the API.
    """

    api_key: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="apiKey"),
        pydantic.Field(
            alias="apiKey",
            description="The authentication config to access the API. Only API key is supported. This field is not supported in Gemini API.",
        ),
    ] = None
    """
    The authentication config to access the API. Only API key is supported. This field is not supported in Gemini API.
    """

    api_key_config: typing_extensions.Annotated[
        typing.Optional[ApiKeyConfig],
        FieldMetadata(alias="apiKeyConfig"),
        pydantic.Field(alias="apiKeyConfig", description="Config for API key auth."),
    ] = None
    """
    Config for API key auth.
    """

    auth_type: typing_extensions.Annotated[
        typing.Optional[AuthType],
        FieldMetadata(alias="authType"),
        pydantic.Field(alias="authType", description="Type of auth scheme."),
    ] = None
    """
    Type of auth scheme.
    """

    google_service_account_config: typing_extensions.Annotated[
        typing.Optional[AuthConfigGoogleServiceAccountConfig],
        FieldMetadata(alias="googleServiceAccountConfig"),
        pydantic.Field(alias="googleServiceAccountConfig", description="Config for Google Service Account auth."),
    ] = None
    """
    Config for Google Service Account auth.
    """

    http_basic_auth_config: typing_extensions.Annotated[
        typing.Optional[AuthConfigHttpBasicAuthConfig],
        FieldMetadata(alias="httpBasicAuthConfig"),
        pydantic.Field(alias="httpBasicAuthConfig", description="Config for HTTP Basic auth."),
    ] = None
    """
    Config for HTTP Basic auth.
    """

    oauth_config: typing_extensions.Annotated[
        typing.Optional[AuthConfigOauthConfig],
        FieldMetadata(alias="oauthConfig"),
        pydantic.Field(alias="oauthConfig", description="Config for user oauth."),
    ] = None
    """
    Config for user oauth.
    """

    oidc_config: typing_extensions.Annotated[
        typing.Optional[AuthConfigOidcConfig],
        FieldMetadata(alias="oidcConfig"),
        pydantic.Field(alias="oidcConfig", description="Config for user OIDC auth."),
    ] = None
    """
    Config for user OIDC auth.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
