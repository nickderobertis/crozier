

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantGroundingProviderProviderSignalResultProviderTypeSignal(enum.StrEnum):
    """
    Contains the "fulfillment type" of provider eg whether it's 0p or System API provider.
    """

    UNKNOWN_TYPE = "UNKNOWN_TYPE"
    ZEROTH_PARTY_TYPE = "ZEROTH_PARTY_TYPE"
    ANDROID_SYSTEM_API_TYPE = "ANDROID_SYSTEM_API_TYPE"
    ANDROID_APP_TYPE = "ANDROID_APP_TYPE"

    def visit(
        self,
        unknown_type: typing.Callable[[], T_Result],
        zeroth_party_type: typing.Callable[[], T_Result],
        android_system_api_type: typing.Callable[[], T_Result],
        android_app_type: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantGroundingProviderProviderSignalResultProviderTypeSignal.UNKNOWN_TYPE:
            return unknown_type()
        if self is AssistantGroundingProviderProviderSignalResultProviderTypeSignal.ZEROTH_PARTY_TYPE:
            return zeroth_party_type()
        if self is AssistantGroundingProviderProviderSignalResultProviderTypeSignal.ANDROID_SYSTEM_API_TYPE:
            return android_system_api_type()
        if self is AssistantGroundingProviderProviderSignalResultProviderTypeSignal.ANDROID_APP_TYPE:
            return android_app_type()
