

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsMusicFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL = "ALLOW_ALL"
    BLOCK_EXPLICIT = "BLOCK_EXPLICIT"
    BLOCK_ALL = "BLOCK_ALL"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all: typing.Callable[[], T_Result],
        block_explicit: typing.Callable[[], T_Result],
        block_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsMusicFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsMusicFilterState.ALLOW_ALL:
            return allow_all()
        if self is AssistantApiSettingsMusicFilterState.BLOCK_EXPLICIT:
            return block_explicit()
        if self is AssistantApiSettingsMusicFilterState.BLOCK_ALL:
            return block_all()
