

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryTokenProvenance(enum.StrEnum):
    UNKNOWN = "UNKNOWN"
    INTENT_PRIMARY = "INTENT_PRIMARY"
    INTENT_COMPONENT = "INTENT_COMPONENT"
    STOPWORD = "STOPWORD"
    CONTEXT_INTENT = "CONTEXT_INTENT"
    CONTEXT_ANSWER_TYPE = "CONTEXT_ANSWER_TYPE"
    CONTEXT_ENTITY_TYPE = "CONTEXT_ENTITY_TYPE"
    PUNCTUATION = "PUNCTUATION"
    LOCATION_ALIAS_ANNOTATION = "LOCATION_ALIAS_ANNOTATION"
    OPTIONALIZED = "OPTIONALIZED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        intent_primary: typing.Callable[[], T_Result],
        intent_component: typing.Callable[[], T_Result],
        stopword: typing.Callable[[], T_Result],
        context_intent: typing.Callable[[], T_Result],
        context_answer_type: typing.Callable[[], T_Result],
        context_entity_type: typing.Callable[[], T_Result],
        punctuation: typing.Callable[[], T_Result],
        location_alias_annotation: typing.Callable[[], T_Result],
        optionalized: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryTokenProvenance.UNKNOWN:
            return unknown()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.INTENT_PRIMARY:
            return intent_primary()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.INTENT_COMPONENT:
            return intent_component()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.STOPWORD:
            return stopword()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.CONTEXT_INTENT:
            return context_intent()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.CONTEXT_ANSWER_TYPE:
            return context_answer_type()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.CONTEXT_ENTITY_TYPE:
            return context_entity_type()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.PUNCTUATION:
            return punctuation()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.LOCATION_ALIAS_ANNOTATION:
            return location_alias_annotation()
        if self is KnowledgeAnswersIntentQueryTokenProvenance.OPTIONALIZED:
            return optionalized()
