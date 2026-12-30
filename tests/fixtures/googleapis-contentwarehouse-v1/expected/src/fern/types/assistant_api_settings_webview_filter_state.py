

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsWebviewFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL_WEBSITES = "ALLOW_ALL_WEBSITES"
    BLOCK_ALL_WEBSITES = "BLOCK_ALL_WEBSITES"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all_websites: typing.Callable[[], T_Result],
        block_all_websites: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsWebviewFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsWebviewFilterState.ALLOW_ALL_WEBSITES:
            return allow_all_websites()
        if self is AssistantApiSettingsWebviewFilterState.BLOCK_ALL_WEBSITES:
            return block_all_websites()
