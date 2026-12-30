

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType(enum.StrEnum):
    """
    Type of provider who provides this channel input.
    """

    UNKNOWN_PROVIDER_TYPE = "UNKNOWN_PROVIDER_TYPE"
    OTT_PROVIDER = "OTT_PROVIDER"
    TUNER = "TUNER"

    def visit(
        self,
        unknown_provider_type: typing.Callable[[], T_Result],
        ott_provider: typing.Callable[[], T_Result],
        tuner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType.UNKNOWN_PROVIDER_TYPE:
            return unknown_provider_type()
        if self is AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType.OTT_PROVIDER:
            return ott_provider()
        if self is AssistantApiLiveTvChannelCapabilitiesChannelsByProviderProviderType.TUNER:
            return tuner()
