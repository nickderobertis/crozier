

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantApiSettingsPodcastFilterState(enum.StrEnum):
    UNKNOWN_STATE = "UNKNOWN_STATE"
    ALLOW_ALL_PODCASTS = "ALLOW_ALL_PODCASTS"
    BLOCK_ALL_PODCASTS = "BLOCK_ALL_PODCASTS"

    def visit(
        self,
        unknown_state: typing.Callable[[], T_Result],
        allow_all_podcasts: typing.Callable[[], T_Result],
        block_all_podcasts: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantApiSettingsPodcastFilterState.UNKNOWN_STATE:
            return unknown_state()
        if self is AssistantApiSettingsPodcastFilterState.ALLOW_ALL_PODCASTS:
            return allow_all_podcasts()
        if self is AssistantApiSettingsPodcastFilterState.BLOCK_ALL_PODCASTS:
            return block_all_podcasts()
