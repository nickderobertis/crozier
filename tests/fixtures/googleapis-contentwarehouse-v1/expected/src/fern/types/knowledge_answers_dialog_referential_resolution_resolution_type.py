

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersDialogReferentialResolutionResolutionType(enum.StrEnum):
    NONE = "NONE"
    SAFT_PRONOUN = "SAFT_PRONOUN"
    NOUN_PHRASE = "NOUN_PHRASE"
    LOCAL_SEMANTIC_FUNCTION_MERGE = "LOCAL_SEMANTIC_FUNCTION_MERGE"
    CONTEXTUAL_SUBGRAMMAR_ANNOTATION = "CONTEXTUAL_SUBGRAMMAR_ANNOTATION"
    RIPPLES_LIST_SELECTION = "RIPPLES_LIST_SELECTION"

    def visit(
        self,
        none: typing.Callable[[], T_Result],
        saft_pronoun: typing.Callable[[], T_Result],
        noun_phrase: typing.Callable[[], T_Result],
        local_semantic_function_merge: typing.Callable[[], T_Result],
        contextual_subgrammar_annotation: typing.Callable[[], T_Result],
        ripples_list_selection: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.NONE:
            return none()
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.SAFT_PRONOUN:
            return saft_pronoun()
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.NOUN_PHRASE:
            return noun_phrase()
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.LOCAL_SEMANTIC_FUNCTION_MERGE:
            return local_semantic_function_merge()
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.CONTEXTUAL_SUBGRAMMAR_ANNOTATION:
            return contextual_subgrammar_annotation()
        if self is KnowledgeAnswersDialogReferentialResolutionResolutionType.RIPPLES_LIST_SELECTION:
            return ripples_list_selection()
