

from __future__ import annotations

import typing

import pydantic
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel, update_forward_refs
from .settings_public_background import SettingsPublicBackground
from .settings_public_favicon import SettingsPublicFavicon
from .settings_public_registration_role import SettingsPublicRegistrationRole
from .settings_storage_asset_presets_item import SettingsStorageAssetPresetsItem
from .settings_storage_asset_transform import SettingsStorageAssetTransform


class Settings(UniversalBaseModel):
    id: typing.Optional[int] = pydantic.Field(default=None)
    """
    Unique identifier for the setting.
    """

    project_name: typing.Optional[str] = pydantic.Field(default=None)
    """
    The name of the project.
    """

    project_url: typing.Optional[str] = pydantic.Field(default=None)
    """
    The url of the project.
    """

    project_color: typing.Optional[str] = pydantic.Field(default=None)
    """
    The brand color of the project.
    """

    project_logo: typing.Optional[str] = pydantic.Field(default=None)
    """
    The logo of the project.
    """

    public_foreground: typing.Optional[str] = pydantic.Field(default=None)
    """
    The foreground of the project.
    """

    public_background: typing.Optional[SettingsPublicBackground] = pydantic.Field(default=None)
    """
    The background of the project.
    """

    public_note: typing.Optional[str] = pydantic.Field(default=None)
    """
    Note rendered on the public pages of the app.
    """

    auth_login_attempts: typing.Optional[int] = pydantic.Field(default=None)
    """
    Allowed authentication login attempts before the user's status is set to blocked.
    """

    auth_password_policy: typing.Optional[str] = pydantic.Field(default=None)
    """
    Authentication password policy.
    """

    storage_asset_transform: typing.Optional[SettingsStorageAssetTransform] = pydantic.Field(default=None)
    """
    What transformations are allowed in the assets endpoint.
    """

    storage_asset_presets: typing.Optional[typing.List[SettingsStorageAssetPresetsItem]] = pydantic.Field(default=None)
    """
    Array of allowed
    """

    custom_css: typing.Optional[str] = None
    storage_default_folder: typing.Optional[str] = pydantic.Field(default=None)
    """
    Default folder to place files
    """

    basemaps: typing.Optional[typing.Any] = None
    mapbox_key: typing.Optional[str] = None
    module_bar: typing.Optional[typing.Any] = None
    project_descriptor: typing.Optional[str] = None
    default_language: typing.Optional[str] = None
    custom_aspect_ratios: typing.Optional[typing.Any] = None
    public_favicon: typing.Optional[SettingsPublicFavicon] = pydantic.Field(default=None)
    """
    $t:field_options.directus_settings.project_favicon_note
    """

    default_appearance: typing.Optional[str] = None
    default_theme_light: typing.Optional[str] = None
    theme_light_overrides: typing.Optional[typing.Any] = None
    default_theme_dark: typing.Optional[str] = None
    theme_dark_overrides: typing.Optional[typing.Any] = None
    report_error_url: typing.Optional[str] = None
    report_bug_url: typing.Optional[str] = None
    report_feature_url: typing.Optional[str] = None
    public_registration: typing.Optional[bool] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.public_registration_note
    """

    public_registration_verify_email: typing.Optional[bool] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.public_registration_verify_email_note
    """

    public_registration_role: typing.Optional[SettingsPublicRegistrationRole] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.public_registration_role_note
    """

    public_registration_email_filter: typing.Optional[typing.Any] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.public_registration_email_filter_note
    """

    visual_editor_urls: typing.Optional[typing.Any] = None
    project_id: typing.Optional[str] = None
    mcp_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.mcp_enabled_note
    """

    mcp_allow_deletes: typing.Optional[bool] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.mcp_allow_deletes_note
    """

    mcp_prompts_collection: typing.Optional[str] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.mcp_prompts_collection_note
    """

    mcp_system_prompt_enabled: typing.Optional[bool] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.mcp_system_prompt_enabled_note
    """

    mcp_system_prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.mcp_system_prompt_note
    """

    project_owner: typing.Optional[str] = None
    project_usage: typing.Optional[str] = None
    org_name: typing.Optional[str] = None
    product_updates: typing.Optional[bool] = None
    project_status: typing.Optional[str] = None
    ai_openai_api_key: typing.Optional[str] = None
    ai_anthropic_api_key: typing.Optional[str] = None
    ai_system_prompt: typing.Optional[str] = pydantic.Field(default=None)
    """
    $t:fields.directus_settings.ai_system_prompt_note
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow


update_forward_refs(Settings)
