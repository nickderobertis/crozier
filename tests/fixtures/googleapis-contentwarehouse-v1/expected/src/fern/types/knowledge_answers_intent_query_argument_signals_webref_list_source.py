

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource(enum.StrEnum):
    """
    This represents which list entities index refers to.
    """

    UNSET = "UNSET"
    INTERPRETATION_LIST = "INTERPRETATION_LIST"
    ANNOTATION_LIST = "ANNOTATION_LIST"
    CANDIDATE_LIST = "CANDIDATE_LIST"

    def visit(
        self,
        unset: typing.Callable[[], T_Result],
        interpretation_list: typing.Callable[[], T_Result],
        annotation_list: typing.Callable[[], T_Result],
        candidate_list: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource.UNSET:
            return unset()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource.INTERPRETATION_LIST:
            return interpretation_list()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource.ANNOTATION_LIST:
            return annotation_list()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsWebrefListSource.CANDIDATE_LIST:
            return candidate_list()
