

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsThirdPartyAppsFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL = "ALLOW_ALL"
    ALLOW_CERTIFIED_FOR_FAMILIES = "ALLOW_CERTIFIED_FOR_FAMILIES"
    BLOCK_ALL = "BLOCK_ALL"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all: typing.Callable[[], T_Result],
        allow_certified_for_families: typing.Callable[[], T_Result],
        block_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsThirdPartyAppsFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsThirdPartyAppsFilterState.ALLOW_ALL:
            return allow_all()
        if self is AssistantApiSettingsThirdPartyAppsFilterState.ALLOW_CERTIFIED_FOR_FAMILIES:
            return allow_certified_for_families()
        if self is AssistantApiSettingsThirdPartyAppsFilterState.BLOCK_ALL:
            return block_all()
