

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType(enum.StrEnum):
    """
    Entity group type of the supported entity. This field should only be set for support on entities.
    """

    QUESTION = "QUESTION"
    ANSWER = "ANSWER"
    INTENT = "INTENT"

    def visit(
        self,
        question: typing.Callable[[], T_Result],
        answer: typing.Callable[[], T_Result],
        intent: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType.QUESTION:
            return question()
        if self is UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType.ANSWER:
            return answer()
        if self is UniversalsearchNewPackerKnowledgeResultSupportProvenanceEntityGroupType.INTENT:
            return intent()
