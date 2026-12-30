

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentSignalsContextResolution(enum.StrEnum):
    """
    How this argument was resolved through context from a previous query. Examples: obama -> "he" is resolved from the Obama entity starbucks -> Q2 is resolved from the list of shops (Attentional Entities)
    """

    NONE = "NONE"
    SAFT_PRONOUN = "SAFT_PRONOUN"
    NOUN_PHRASE = "NOUN_PHRASE"
    LOCAL_SEMANTIC_FUNCTION_MERGE = "LOCAL_SEMANTIC_FUNCTION_MERGE"
    CONTEXTUAL_SUBGRAMMAR_ANNOTATION = "CONTEXTUAL_SUBGRAMMAR_ANNOTATION"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        saft_pronoun: typing.Callable[[], T_Result],
        noun_phrase: typing.Callable[[], T_Result],
        local_semantic_function_merge: typing.Callable[[], T_Result],
        contextual_subgrammar_annotation: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentSignalsContextResolution.NONE:
            return none()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsContextResolution.SAFT_PRONOUN:
            return saft_pronoun()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsContextResolution.NOUN_PHRASE:
            return noun_phrase()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsContextResolution.LOCAL_SEMANTIC_FUNCTION_MERGE:
            return local_semantic_function_merge()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsContextResolution.CONTEXTUAL_SUBGRAMMAR_ANNOTATION:
            return contextual_subgrammar_annotation()
