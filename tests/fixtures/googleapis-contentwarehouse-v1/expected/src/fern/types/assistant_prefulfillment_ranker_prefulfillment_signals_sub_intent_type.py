

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType(enum.StrEnum):
    SUB_INTENT_TYPE_UNKNOWN = "SUB_INTENT_TYPE_UNKNOWN"
    SUB_INTENT_TYPE_TV_FALLBACK_SEARCH_INTENT = "SUB_INTENT_TYPE_TV_FALLBACK_SEARCH_INTENT"
    SUB_INTENT_TYPE_PODCAST = "SUB_INTENT_TYPE_PODCAST"
    SUB_INTENT_TYPE_MUSIC_INITIATION_INTENT = "SUB_INTENT_TYPE_MUSIC_INITIATION_INTENT"
    SUB_INTENT_TYPE_PLAY_RADIO_INTENT = "SUB_INTENT_TYPE_PLAY_RADIO_INTENT"
    SUB_INTENT_TYPE_PLAY_TVM_INTENT = "SUB_INTENT_TYPE_PLAY_TVM_INTENT"
    SUB_INTENT_TYPE_PLAY_VIDEO_INTENT = "SUB_INTENT_TYPE_PLAY_VIDEO_INTENT"
    SUB_INTENT_TYPE_BROWSE_VIDEO_INTENT = "SUB_INTENT_TYPE_BROWSE_VIDEO_INTENT"

    def visit(
        self,
        sub_intent_type_unknown: typing.Callable[[], T_Result],
        sub_intent_type_tv_fallback_search_intent: typing.Callable[[], T_Result],
        sub_intent_type_podcast: typing.Callable[[], T_Result],
        sub_intent_type_music_initiation_intent: typing.Callable[[], T_Result],
        sub_intent_type_play_radio_intent: typing.Callable[[], T_Result],
        sub_intent_type_play_tvm_intent: typing.Callable[[], T_Result],
        sub_intent_type_play_video_intent: typing.Callable[[], T_Result],
        sub_intent_type_browse_video_intent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_UNKNOWN:
            return sub_intent_type_unknown()
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_TV_FALLBACK_SEARCH_INTENT
        ):
            return sub_intent_type_tv_fallback_search_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_PODCAST:
            return sub_intent_type_podcast()
        if (
            self
            is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_MUSIC_INITIATION_INTENT
        ):
            return sub_intent_type_music_initiation_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_PLAY_RADIO_INTENT:
            return sub_intent_type_play_radio_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_PLAY_TVM_INTENT:
            return sub_intent_type_play_tvm_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_PLAY_VIDEO_INTENT:
            return sub_intent_type_play_video_intent()
        if self is AssistantPrefulfillmentRankerPrefulfillmentSignalsSubIntentType.SUB_INTENT_TYPE_BROWSE_VIDEO_INTENT:
            return sub_intent_type_browse_video_intent()
