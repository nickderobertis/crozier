

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from .auth_settings_auth_type import AuthSettingsAuthType


class AuthSettings(UniversalBaseModel):
    """
    Model representing authentication settings for MCP.
    """

    auth_type: typing.Optional[AuthSettingsAuthType] = None
    oauth_host: typing.Optional[str] = None
    oauth_port: typing.Optional[str] = None
    oauth_server_url: typing.Optional[str] = None
    oauth_callback_path: typing.Optional[str] = pydantic.Field(default=None)
    """
    Deprecated: Use oauth_callback_url instead
    """

    oauth_callback_url: typing.Optional[str] = None
    oauth_client_id: typing.Optional[str] = None
    oauth_client_secret: typing.Optional[str] = None
    oauth_auth_url: typing.Optional[str] = None
    oauth_token_url: typing.Optional[str] = None
    oauth_mcp_scope: typing.Optional[str] = None
    oauth_provider_scope: typing.Optional[str] = None

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
