

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsCommunicationsFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL = "ALLOW_ALL"
    BLOCK_CALLS_AND_MESSAGES = "BLOCK_CALLS_AND_MESSAGES"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all: typing.Callable[[], T_Result],
        block_calls_and_messages: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsCommunicationsFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsCommunicationsFilterState.ALLOW_ALL:
            return allow_all()
        if self is AssistantApiSettingsCommunicationsFilterState.BLOCK_CALLS_AND_MESSAGES:
            return block_calls_and_messages()
