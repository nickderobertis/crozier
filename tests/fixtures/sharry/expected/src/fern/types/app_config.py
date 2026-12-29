

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .app_config_initial_page import AppConfigInitialPage
from .o_auth_item import OAuthItem


class AppConfig(UniversalBaseModel):
    """
    Initial configuration.
    """

    app_name: typing_extensions.Annotated[str, FieldMetadata(alias="appName"), pydantic.Field(alias="appName")]
    base_url: typing_extensions.Annotated[str, FieldMetadata(alias="baseUrl"), pydantic.Field(alias="baseUrl")]
    logo_url: typing_extensions.Annotated[str, FieldMetadata(alias="logoUrl"), pydantic.Field(alias="logoUrl")]
    logo_url_dark: typing_extensions.Annotated[
        str, FieldMetadata(alias="logoUrlDark"), pydantic.Field(alias="logoUrlDark")
    ]
    icon_url: typing_extensions.Annotated[str, FieldMetadata(alias="iconUrl"), pydantic.Field(alias="iconUrl")]
    icon_url_dark: typing_extensions.Annotated[
        str, FieldMetadata(alias="iconUrlDark"), pydantic.Field(alias="iconUrlDark")
    ]
    footer_text: typing_extensions.Annotated[str, FieldMetadata(alias="footerText"), pydantic.Field(alias="footerText")]
    footer_visible: typing_extensions.Annotated[
        bool, FieldMetadata(alias="footerVisible"), pydantic.Field(alias="footerVisible")
    ]
    signup_mode: typing_extensions.Annotated[str, FieldMetadata(alias="signupMode"), pydantic.Field(alias="signupMode")]
    oauth_config: typing_extensions.Annotated[
        typing.List[OAuthItem], FieldMetadata(alias="oauthConfig"), pydantic.Field(alias="oauthConfig")
    ]
    chunk_size: typing_extensions.Annotated[int, FieldMetadata(alias="chunkSize"), pydantic.Field(alias="chunkSize")]
    retry_delays: typing_extensions.Annotated[
        typing.List[int], FieldMetadata(alias="retryDelays"), pydantic.Field(alias="retryDelays")
    ]
    max_validity: typing_extensions.Annotated[
        int, FieldMetadata(alias="maxValidity"), pydantic.Field(alias="maxValidity")
    ]
    max_size: typing_extensions.Annotated[int, FieldMetadata(alias="maxSize"), pydantic.Field(alias="maxSize")]
    mail_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="mailEnabled"), pydantic.Field(alias="mailEnabled")
    ]
    welcome_message: typing_extensions.Annotated[
        str, FieldMetadata(alias="welcomeMessage"), pydantic.Field(alias="welcomeMessage")
    ]
    default_language: typing_extensions.Annotated[
        str, FieldMetadata(alias="defaultLanguage"), pydantic.Field(alias="defaultLanguage")
    ]
    auth_refresh_time: typing_extensions.Annotated[
        int, FieldMetadata(alias="authRefreshTime"), pydantic.Field(alias="authRefreshTime")
    ]
    initial_page: typing_extensions.Annotated[
        AppConfigInitialPage,
        FieldMetadata(alias="initialPage"),
        pydantic.Field(alias="initialPage", description="The inital page to show after logging in."),
    ]
    """
    The inital page to show after logging in.
    """

    oauth_only: typing_extensions.Annotated[bool, FieldMetadata(alias="oauthOnly"), pydantic.Field(alias="oauthOnly")]
    alias_member_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="aliasMemberEnabled"), pydantic.Field(alias="aliasMemberEnabled")
    ]
    default_validity: typing_extensions.Annotated[
        int, FieldMetadata(alias="defaultValidity"), pydantic.Field(alias="defaultValidity")
    ]
    initial_theme: typing_extensions.Annotated[
        str, FieldMetadata(alias="initialTheme"), pydantic.Field(alias="initialTheme")
    ]
    oauth_auto_redirect: typing_extensions.Annotated[
        bool, FieldMetadata(alias="oauthAutoRedirect"), pydantic.Field(alias="oauthAutoRedirect")
    ]
    proxy_auth_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="proxyAuthEnabled"), pydantic.Field(alias="proxyAuthEnabled")
    ]
    proxy_only: typing_extensions.Annotated[bool, FieldMetadata(alias="proxyOnly"), pydantic.Field(alias="proxyOnly")]
    hide_login_form: typing_extensions.Annotated[
        bool, FieldMetadata(alias="hideLoginForm"), pydantic.Field(alias="hideLoginForm")
    ]
    zip_max_size: typing_extensions.Annotated[
        int, FieldMetadata(alias="zipMaxSize"), pydantic.Field(alias="zipMaxSize")
    ]
    default_timezone: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="defaultTimezone"),
        pydantic.Field(
            alias="defaultTimezone",
            description='Optional IANA timezone ID (e.g. "Europe/Paris", "America/New_York")\nset by the server administrator as a fallback default. Used as the\ninitial timezone for all users before browser auto-detection resolves.\nPriority order: user preference (stored in browser) > browser\nauto-detect > this server default > UTC.\nIf absent or empty, UTC is used (preserving previous behavior).',
        ),
    ] = None
    """
    Optional IANA timezone ID (e.g. "Europe/Paris", "America/New_York")
    set by the server administrator as a fallback default. Used as the
    initial timezone for all users before browser auto-detection resolves.
    Priority order: user preference (stored in browser) > browser
    auto-detect > this server default > UTC.
    If absent or empty, UTC is used (preserving previous behavior).
    """

    share_password_required: typing_extensions.Annotated[
        bool,
        FieldMetadata(alias="sharePasswordRequired"),
        pydantic.Field(
            alias="sharePasswordRequired",
            description="When true, authenticated users must set a password when\ncreating a share. The server enforces this on every upload\npath; the UI shows the password field as required and blocks\nsubmission without one.",
        ),
    ]
    """
    When true, authenticated users must set a password when
    creating a share. The server enforces this on every upload
    path; the UI shows the password field as required and blocks
    submission without one.
    """

    auto_publish_enabled: typing_extensions.Annotated[
        bool, FieldMetadata(alias="autoPublishEnabled"), pydantic.Field(alias="autoPublishEnabled")
    ]

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
