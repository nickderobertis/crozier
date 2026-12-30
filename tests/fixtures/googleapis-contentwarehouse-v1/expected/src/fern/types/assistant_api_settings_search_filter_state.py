

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsSearchFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_SAFE_SEARCH = "ALLOW_SAFE_SEARCH"
    BLOCK_SEARCH = "BLOCK_SEARCH"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_safe_search: typing.Callable[[], T_Result],
        block_search: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsSearchFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsSearchFilterState.ALLOW_SAFE_SEARCH:
            return allow_safe_search()
        if self is AssistantApiSettingsSearchFilterState.BLOCK_SEARCH:
            return block_search()
