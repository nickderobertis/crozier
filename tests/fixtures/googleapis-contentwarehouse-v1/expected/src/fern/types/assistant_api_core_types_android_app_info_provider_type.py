

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiCoreTypesAndroidAppInfoProviderType(enum.StrEnum):
    """
    The OemProviderType is specific for OEM system Android apps. For example, in Auto Embedded, the OEM will have a system Radio/Media app. The system app’s capabilities/core functionalities are captured here. For physical media sources, the OEM may decide to implement one media app (thus, one package name) that handles multiple physical media sources. For these cases, each physical media source will be sent as different providers even though the package name is the same.
    """

    UNKNOWN_OEM_PROVIDER_TYPE = "UNKNOWN_OEM_PROVIDER_TYPE"
    RADIO_PROVIDER_TYPE = "RADIO_PROVIDER_TYPE"
    SXM_RADIO_PROVIDER_TYPE = "SXM_RADIO_PROVIDER_TYPE"

    def visit(
        self,
        unknown_oem_provider_type: typing.Callable[[], T_Result],
        radio_provider_type: typing.Callable[[], T_Result],
        sxm_radio_provider_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiCoreTypesAndroidAppInfoProviderType.UNKNOWN_OEM_PROVIDER_TYPE:
            return unknown_oem_provider_type()
        if self is AssistantApiCoreTypesAndroidAppInfoProviderType.RADIO_PROVIDER_TYPE:
            return radio_provider_type()
        if self is AssistantApiCoreTypesAndroidAppInfoProviderType.SXM_RADIO_PROVIDER_TYPE:
            return sxm_radio_provider_type()
