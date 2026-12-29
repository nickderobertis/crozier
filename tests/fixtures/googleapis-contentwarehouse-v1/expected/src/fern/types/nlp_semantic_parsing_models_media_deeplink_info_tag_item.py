

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingModelsMediaDeeplinkInfoTagItem(enum.StrEnum):
    UNKNOWN_TAG = "UNKNOWN_TAG"
    SEED_RADIO = "SEED_RADIO"
    VIDEO_TAG = "VIDEO_TAG"
    TOP_TRACKS = "TOP_TRACKS"
    RECORDED = "RECORDED"
    LIVE = "LIVE"
    FOLLOWED_BY_SEED_RADIO = "FOLLOWED_BY_SEED_RADIO"

    def visit(
        self,
        unknown_tag: typing.Callable[[], T_Result],
        seed_radio: typing.Callable[[], T_Result],
        video_tag: typing.Callable[[], T_Result],
        top_tracks: typing.Callable[[], T_Result],
        recorded: typing.Callable[[], T_Result],
        live: typing.Callable[[], T_Result],
        followed_by_seed_radio: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.UNKNOWN_TAG:
            return unknown_tag()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.SEED_RADIO:
            return seed_radio()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.VIDEO_TAG:
            return video_tag()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.TOP_TRACKS:
            return top_tracks()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.RECORDED:
            return recorded()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.LIVE:
            return live()
        if self is NlpSemanticParsingModelsMediaDeeplinkInfoTagItem.FOLLOWED_BY_SEED_RADIO:
            return followed_by_seed_radio()
