

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryIdentifierIdType(enum.StrEnum):
    UNKNOWN_ID_TYPE = "UNKNOWN_ID_TYPE"
    ALARM = "ALARM"
    CALENDAR = "CALENDAR"
    CALENDAR_EVENT = "CALENDAR_EVENT"
    KG = "KG"
    LIST = "LIST"
    LIST_ITEM = "LIST_ITEM"
    NOTE = "NOTE"
    PROVIDER = "PROVIDER"
    STOPWATCH = "STOPWATCH"
    TIMER = "TIMER"
    DEVICE = "DEVICE"
    DEVICE_SETTING = "DEVICE_SETTING"
    ROOM = "ROOM"
    STRUCTURE = "STRUCTURE"
    ZONE = "ZONE"
    TRAIT_ATTRIBUTE_VALUE = "TRAIT_ATTRIBUTE_VALUE"
    TRAIT_SEMANTIC_VALUE = "TRAIT_SEMANTIC_VALUE"
    REMINDER = "REMINDER"
    RECIPE = "RECIPE"
    PERSON = "PERSON"
    COMM_ENDPOINT = "COMM_ENDPOINT"
    CALL_LOG = "CALL_LOG"
    NEWS = "NEWS"
    MEDIA = "MEDIA"
    CONCEPT = "CONCEPT"
    RELATION = "RELATION"
    ATTENTIONAL_ENTITY = "ATTENTIONAL_ENTITY"
    AUDIO_MESSAGE_METADATA_ID = "AUDIO_MESSAGE_METADATA_ID"
    BROADCAST = "BROADCAST"
    MESSAGE_CONTENT = "MESSAGE_CONTENT"
    INLINE_INVENTORY = "INLINE_INVENTORY"
    MEDIA_PLAYBACK = "MEDIA_PLAYBACK"
    CONCEPT_ID = "CONCEPT_ID"

    def visit(
        self,
        unknown_id_type: typing.Callable[[], T_Result],
        alarm: typing.Callable[[], T_Result],
        calendar: typing.Callable[[], T_Result],
        calendar_event: typing.Callable[[], T_Result],
        kg: typing.Callable[[], T_Result],
        list_: typing.Callable[[], T_Result],
        list_item: typing.Callable[[], T_Result],
        note: typing.Callable[[], T_Result],
        provider: typing.Callable[[], T_Result],
        stopwatch: typing.Callable[[], T_Result],
        timer: typing.Callable[[], T_Result],
        device: typing.Callable[[], T_Result],
        device_setting: typing.Callable[[], T_Result],
        room: typing.Callable[[], T_Result],
        structure: typing.Callable[[], T_Result],
        zone: typing.Callable[[], T_Result],
        trait_attribute_value: typing.Callable[[], T_Result],
        trait_semantic_value: typing.Callable[[], T_Result],
        reminder: typing.Callable[[], T_Result],
        recipe: typing.Callable[[], T_Result],
        person: typing.Callable[[], T_Result],
        comm_endpoint: typing.Callable[[], T_Result],
        call_log: typing.Callable[[], T_Result],
        news: typing.Callable[[], T_Result],
        media: typing.Callable[[], T_Result],
        concept: typing.Callable[[], T_Result],
        relation: typing.Callable[[], T_Result],
        attentional_entity: typing.Callable[[], T_Result],
        audio_message_metadata_id: typing.Callable[[], T_Result],
        broadcast: typing.Callable[[], T_Result],
        message_content: typing.Callable[[], T_Result],
        inline_inventory: typing.Callable[[], T_Result],
        media_playback: typing.Callable[[], T_Result],
        concept_id: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.UNKNOWN_ID_TYPE:
            return unknown_id_type()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.ALARM:
            return alarm()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.CALENDAR:
            return calendar()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.CALENDAR_EVENT:
            return calendar_event()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.KG:
            return kg()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.LIST:
            return list_()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.LIST_ITEM:
            return list_item()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.NOTE:
            return note()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.PROVIDER:
            return provider()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.STOPWATCH:
            return stopwatch()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.TIMER:
            return timer()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.DEVICE:
            return device()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.DEVICE_SETTING:
            return device_setting()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.ROOM:
            return room()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.STRUCTURE:
            return structure()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.ZONE:
            return zone()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.TRAIT_ATTRIBUTE_VALUE:
            return trait_attribute_value()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.TRAIT_SEMANTIC_VALUE:
            return trait_semantic_value()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.REMINDER:
            return reminder()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.RECIPE:
            return recipe()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.PERSON:
            return person()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.COMM_ENDPOINT:
            return comm_endpoint()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.CALL_LOG:
            return call_log()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.NEWS:
            return news()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.MEDIA:
            return media()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.CONCEPT:
            return concept()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.RELATION:
            return relation()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.ATTENTIONAL_ENTITY:
            return attentional_entity()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.AUDIO_MESSAGE_METADATA_ID:
            return audio_message_metadata_id()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.BROADCAST:
            return broadcast()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.MESSAGE_CONTENT:
            return message_content()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.INLINE_INVENTORY:
            return inline_inventory()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.MEDIA_PLAYBACK:
            return media_playback()
        if self is KnowledgeAnswersIntentQueryIdentifierIdType.CONCEPT_ID:
            return concept_id()
