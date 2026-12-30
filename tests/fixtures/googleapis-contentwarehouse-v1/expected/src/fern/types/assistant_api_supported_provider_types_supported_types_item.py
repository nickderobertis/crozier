

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSupportedProviderTypesSupportedTypesItem(enum.StrEnum):
    PROVIDER_TYPE_UNSPECIFIED = "PROVIDER_TYPE_UNSPECIFIED"
    ANDROID_APP = "ANDROID_APP"
    CAST_APP = "CAST_APP"
    CLOUD_PROVIDER = "CLOUD_PROVIDER"
    SIP_PROVIDER = "SIP_PROVIDER"
    IOS_APP = "IOS_APP"
    INTERNAL_PROVIDER = "INTERNAL_PROVIDER"
    WEB_PROVIDER = "WEB_PROVIDER"
    KAIOS_APP = "KAIOS_APP"
    HOME_APP = "HOME_APP"
    CHROMEOS_APP = "CHROMEOS_APP"

    def visit(
        self,
        provider_type_unspecified: typing.Callable[[], T_Result],
        android_app: typing.Callable[[], T_Result],
        cast_app: typing.Callable[[], T_Result],
        cloud_provider: typing.Callable[[], T_Result],
        sip_provider: typing.Callable[[], T_Result],
        ios_app: typing.Callable[[], T_Result],
        internal_provider: typing.Callable[[], T_Result],
        web_provider: typing.Callable[[], T_Result],
        kaios_app: typing.Callable[[], T_Result],
        home_app: typing.Callable[[], T_Result],
        chromeos_app: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.PROVIDER_TYPE_UNSPECIFIED:
            return provider_type_unspecified()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.ANDROID_APP:
            return android_app()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.CAST_APP:
            return cast_app()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.CLOUD_PROVIDER:
            return cloud_provider()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.SIP_PROVIDER:
            return sip_provider()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.IOS_APP:
            return ios_app()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.INTERNAL_PROVIDER:
            return internal_provider()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.WEB_PROVIDER:
            return web_provider()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.KAIOS_APP:
            return kaios_app()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.HOME_APP:
            return home_app()
        if self is AssistantApiSupportedProviderTypesSupportedTypesItem.CHROMEOS_APP:
            return chromeos_app()
