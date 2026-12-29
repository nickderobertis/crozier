

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiLiveTvProviderProviderType(enum.StrEnum):
    UNKNOWN_PROVIDER_TYPE = "UNKNOWN_PROVIDER_TYPE"
    OTT_PROVIDER = "OTT_PROVIDER"
    TUNER = "TUNER"

    def visit(
        self,
        unknown_provider_type: typing.Callable[[], T_Result],
        ott_provider: typing.Callable[[], T_Result],
        tuner: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiLiveTvProviderProviderType.UNKNOWN_PROVIDER_TYPE:
            return unknown_provider_type()
        if self is AssistantApiLiveTvProviderProviderType.OTT_PROVIDER:
            return ott_provider()
        if self is AssistantApiLiveTvProviderProviderType.TUNER:
            return tuner()
