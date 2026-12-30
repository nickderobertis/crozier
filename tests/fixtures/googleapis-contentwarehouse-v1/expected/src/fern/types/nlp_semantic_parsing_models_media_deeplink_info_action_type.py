

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaDeeplinkInfoActionType(enum.StrEnum):
    """
    The type of the deeplink. Sometimes the deeplink is not only used for playing media, but also used for other actions. For example, the deeplink could be for playing a movie trailer from YouTube or recording a movie from YouTube TV.
    """

    UNSPECIFIED = "UNSPECIFIED"
    PLAY = "PLAY"
    PLAY_TRAILER = "PLAY_TRAILER"
    RECORD = "RECORD"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        play: typing.Callable[[], T_Result],
        play_trailer: typing.Callable[[], T_Result],
        record: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoActionType.UNSPECIFIED:
            return unspecified()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoActionType.PLAY:
            return play()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoActionType.PLAY_TRAILER:
            return play_trailer()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoActionType.RECORD:
            return record()
