

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsVideoFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL = "ALLOW_ALL"
    BLOCK_MATURE_CONTENT = "BLOCK_MATURE_CONTENT"
    BLOCK_ALL = "BLOCK_ALL"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all: typing.Callable[[], T_Result],
        block_mature_content: typing.Callable[[], T_Result],
        block_all: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsVideoFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsVideoFilterState.ALLOW_ALL:
            return allow_all()
        if self is AssistantApiSettingsVideoFilterState.BLOCK_MATURE_CONTENT:
            return block_mature_content()
        if self is AssistantApiSettingsVideoFilterState.BLOCK_ALL:
            return block_all()
