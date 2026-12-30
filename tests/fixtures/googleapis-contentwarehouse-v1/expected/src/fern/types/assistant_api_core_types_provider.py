

import typing

import pydantic
import typing_extensions
from ..core.pydantic_utilities import IS_PYDANTIC_V2, UniversalBaseModel
from ..core.serialization import FieldMetadata
from .assistant_api_core_types_android_app_info import AssistantApiCoreTypesAndroidAppInfo
from .assistant_api_core_types_cast_app_info import AssistantApiCoreTypesCastAppInfo
from .assistant_api_core_types_chrome_os_app_info import AssistantApiCoreTypesChromeOsAppInfo
from .assistant_api_core_types_cloud_provider_info import AssistantApiCoreTypesCloudProviderInfo
from .assistant_api_core_types_home_app_info import AssistantApiCoreTypesHomeAppInfo
from .assistant_api_core_types_internal_provider_info import AssistantApiCoreTypesInternalProviderInfo
from .assistant_api_core_types_ios_app_info import AssistantApiCoreTypesIosAppInfo
from .assistant_api_core_types_kai_os_app_info import AssistantApiCoreTypesKaiOsAppInfo
from .assistant_api_core_types_sip_provider_info import AssistantApiCoreTypesSipProviderInfo
from .assistant_api_core_types_web_provider_info import AssistantApiCoreTypesWebProviderInfo


class AssistantApiCoreTypesProvider(UniversalBaseModel):
    """
    Provider. Like, Spotify or iHeartRadio. Next ID: 13
    """

    android_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesAndroidAppInfo],
        FieldMetadata(alias="androidAppInfo"),
        pydantic.Field(alias="androidAppInfo", description="The android app information of the provider."),
    ] = None
    """
    The android app information of the provider.
    """

    cast_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCastAppInfo],
        FieldMetadata(alias="castAppInfo"),
        pydantic.Field(alias="castAppInfo", description="The cast app information of the provider."),
    ] = None
    """
    The cast app information of the provider.
    """

    chromeos_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesChromeOsAppInfo],
        FieldMetadata(alias="chromeosAppInfo"),
        pydantic.Field(alias="chromeosAppInfo", description="The ChromeOS app information of the provider."),
    ] = None
    """
    The ChromeOS app information of the provider.
    """

    cloud_provider_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesCloudProviderInfo],
        FieldMetadata(alias="cloudProviderInfo"),
        pydantic.Field(alias="cloudProviderInfo", description="The third party provider information."),
    ] = None
    """
    The third party provider information.
    """

    fallback_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="fallbackUrl"),
        pydantic.Field(alias="fallbackUrl", description="A URL to fallback to if app can not be opened."),
    ] = None
    """
    A URL to fallback to if app can not be opened.
    """

    home_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesHomeAppInfo],
        FieldMetadata(alias="homeAppInfo"),
        pydantic.Field(alias="homeAppInfo"),
    ] = None
    icon_image_url: typing_extensions.Annotated[
        typing.Optional[str],
        FieldMetadata(alias="iconImageUrl"),
        pydantic.Field(
            alias="iconImageUrl",
            description="Public URL pointing to an icon image for the provider. e.g. https://lh3.googleusercontent.com/UrY7BAZ-XfXGpfkeWg0zCCeo-7ras4DCoRalC_WXXWTK9q5b0Iw7B0YQMsVxZaNB7DM",
        ),
    ] = None
    """
    Public URL pointing to an icon image for the provider. e.g. https://lh3.googleusercontent.com/UrY7BAZ-XfXGpfkeWg0zCCeo-7ras4DCoRalC_WXXWTK9q5b0Iw7B0YQMsVxZaNB7DM
    """

    internal_provider_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesInternalProviderInfo],
        FieldMetadata(alias="internalProviderInfo"),
        pydantic.Field(alias="internalProviderInfo", description="The internal assistant provider information."),
    ] = None
    """
    The internal assistant provider information.
    """

    ios_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesIosAppInfo],
        FieldMetadata(alias="iosAppInfo"),
        pydantic.Field(alias="iosAppInfo", description="The iOS app information of the provider."),
    ] = None
    """
    The iOS app information of the provider.
    """

    kaios_app_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesKaiOsAppInfo],
        FieldMetadata(alias="kaiosAppInfo"),
        pydantic.Field(alias="kaiosAppInfo", description="The KaiOS app information of the provider."),
    ] = None
    """
    The KaiOS app information of the provider.
    """

    sip_provider_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesSipProviderInfo],
        FieldMetadata(alias="sipProviderInfo"),
        pydantic.Field(alias="sipProviderInfo", description="The sip information of the provider."),
    ] = None
    """
    The sip information of the provider.
    """

    web_provider_info: typing_extensions.Annotated[
        typing.Optional[AssistantApiCoreTypesWebProviderInfo],
        FieldMetadata(alias="webProviderInfo"),
        pydantic.Field(alias="webProviderInfo", description="The web provider information."),
    ] = None
    """
    The web provider information.
    """

    if IS_PYDANTIC_V2:
        model_config: typing.ClassVar[pydantic.ConfigDict] = pydantic.ConfigDict(extra="allow", frozen=True)
    else:

        class Config:
            frozen = True
            smart_union = True
            extra = pydantic.Extra.allow
