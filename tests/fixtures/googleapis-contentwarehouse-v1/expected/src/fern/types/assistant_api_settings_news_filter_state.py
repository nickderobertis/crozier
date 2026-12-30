

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsNewsFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL_NEWS = "ALLOW_ALL_NEWS"
    BLOCK_ALL_NEWS = "BLOCK_ALL_NEWS"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all_news: typing.Callable[[], T_Result],
        block_all_news: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsNewsFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsNewsFilterState.ALLOW_ALL_NEWS:
            return allow_all_news()
        if self is AssistantApiSettingsNewsFilterState.BLOCK_ALL_NEWS:
            return block_all_news()
