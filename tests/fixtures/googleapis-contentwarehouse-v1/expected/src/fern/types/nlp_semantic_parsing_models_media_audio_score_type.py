

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaAudioScoreType(enum.StrEnum):
    """
    If any of movie, game or tv show fields is populated this field indicates specific score type requested in the query. E.g. for [play soundtrack from frozen] this field is SOUNDTRACK, for [play frozen song] this field is THEME_SONG.
    """

    UNKNOWN = "UNKNOWN"
    SOUNDTRACK = "SOUNDTRACK"
    THEME_SONG = "THEME_SONG"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        soundtrack: typing.Callable[[], T_Result],
        theme_song: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaAudioScoreType.UNKNOWN:
            return unknown()
        if self is NlpSemanticParsingModelsMediaAudioScoreType.SOUNDTRACK:
            return soundtrack()
        if self is NlpSemanticParsingModelsMediaAudioScoreType.THEME_SONG:
            return theme_song()
