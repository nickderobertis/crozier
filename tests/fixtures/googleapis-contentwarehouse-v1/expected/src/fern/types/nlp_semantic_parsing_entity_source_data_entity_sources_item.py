

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingEntitySourceDataEntitySourcesItem(enum.StrEnum):
    UNKNOWN_ENTITY_SOURCE = "UNKNOWN_ENTITY_SOURCE"
    QREF_PERSONAL_WALDREF = "QREF_PERSONAL_WALDREF"
    QREF_PERSONAL_TOPIC_SERVER = "QREF_PERSONAL_TOPIC_SERVER"
    MYENTITIES_MODEL_T = "MYENTITIES_MODEL_T"

    def visit(
        self,
        unknown_entity_source: typing.Callable[[], T_Result],
        qref_personal_waldref: typing.Callable[[], T_Result],
        qref_personal_topic_server: typing.Callable[[], T_Result],
        myentities_model_t: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingEntitySourceDataEntitySourcesItem.UNKNOWN_ENTITY_SOURCE:
            return unknown_entity_source()
        if self is NlpSemanticParsingEntitySourceDataEntitySourcesItem.QREF_PERSONAL_WALDREF:
            return qref_personal_waldref()
        if self is NlpSemanticParsingEntitySourceDataEntitySourcesItem.QREF_PERSONAL_TOPIC_SERVER:
            return qref_personal_topic_server()
        if self is NlpSemanticParsingEntitySourceDataEntitySourcesItem.MYENTITIES_MODEL_T:
            return myentities_model_t()
