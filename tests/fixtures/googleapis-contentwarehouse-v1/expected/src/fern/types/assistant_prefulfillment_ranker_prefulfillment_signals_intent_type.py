

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType(enum.StrEnum):
    """
    intent_type differentiates between intents that share the top level intent name. For eg: for TV_FALLBACK_SEARCH_INTENT, the top level intent name must be "Find_media" and the media_object argument within it must be of type "Media_unspecified".
    """

    UNKNOWN_INTENT_TYPE = "UNKNOWN_INTENT_TYPE"
    PLAY_MEDIA_MUSIC = "PLAY_MEDIA_MUSIC"
    PLAY_MEDIA_PODCAST = "PLAY_MEDIA_PODCAST"
    FIND_MEDIA_TV_FALLBACK = "FIND_MEDIA_TV_FALLBACK"
    PLAY_MEDIA_VIDEO = "PLAY_MEDIA_VIDEO"
    ALARMS_AND_TIMERS = "ALARMS_AND_TIMERS"
    HEALTH_AND_FITNESS = "HEALTH_AND_FITNESS"
    PLAY_MEDIA_RADIO = "PLAY_MEDIA_RADIO"
    PLAY_TVM = "PLAY_TVM"

    def visit(
        self,
        unknown_intent_type: typing.Callable[[], T_Result],
        play_media_music: typing.Callable[[], T_Result],
        play_media_podcast: typing.Callable[[], T_Result],
        find_media_tv_fallback: typing.Callable[[], T_Result],
        play_media_video: typing.Callable[[], T_Result],
        alarms_and_timers: typing.Callable[[], T_Result],
        health_and_fitness: typing.Callable[[], T_Result],
        play_media_radio: typing.Callable[[], T_Result],
        play_tvm: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.UNKNOWN_INTENT_TYPE:
            return unknown_intent_type()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.PLAY_MEDIA_MUSIC:
            return play_media_music()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.PLAY_MEDIA_PODCAST:
            return play_media_podcast()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.FIND_MEDIA_TV_FALLBACK:
            return find_media_tv_fallback()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.PLAY_MEDIA_VIDEO:
            return play_media_video()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.ALARMS_AND_TIMERS:
            return alarms_and_timers()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.HEALTH_AND_FITNESS:
            return health_and_fitness()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.PLAY_MEDIA_RADIO:
            return play_media_radio()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsIntentType.PLAY_TVM:
            return play_tvm()
