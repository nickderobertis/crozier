

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaMusicPlaylistSpecial(enum.StrEnum):
    NONE = "NONE"
    THUMBS_UP = "THUMBS_UP"
    LAST_ADDED = "LAST_ADDED"
    FREE_AND_PURCHASED = "FREE_AND_PURCHASED"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        thumbs_up: typing.Callable[[], T_Result],
        last_added: typing.Callable[[], T_Result],
        free_and_purchased: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaMusicPlaylistSpecial.NONE:
            return none()
        if self is NlpSemanticParsingModelsMediaMusicPlaylistSpecial.THUMBS_UP:
            return thumbs_up()
        if self is NlpSemanticParsingModelsMediaMusicPlaylistSpecial.LAST_ADDED:
            return last_added()
        if self is NlpSemanticParsingModelsMediaMusicPlaylistSpecial.FREE_AND_PURCHASED:
            return free_and_purchased()
