

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsVideoFilterProviderFilterState(enum.StrEnum):
    """
    Represents the state for the video provider filter.
    """

    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL_PROVIDERS = "ALLOW_ALL_PROVIDERS"
    ALLOW_WHITELISTED_PROVIDERS = "ALLOW_WHITELISTED_PROVIDERS"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all_providers: typing.Callable[[], T_Result],
        allow_whitelisted_providers: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsVideoFilterProviderFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsVideoFilterProviderFilterState.ALLOW_ALL_PROVIDERS:
            return allow_all_providers()
        if self is AssistantApiSettingsVideoFilterProviderFilterState.ALLOW_WHITELISTED_PROVIDERS:
            return allow_whitelisted_providers()
