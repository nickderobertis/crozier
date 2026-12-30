

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ResearchScienceSearchFieldOfStudyInfoClassificationSource(enum.StrEnum):
    """
    The classification source that determines the field of study label.
    """

    UNKNOWN = "UNKNOWN"
    INFERENCE = "INFERENCE"
    KNOWLEDGE_GRAPH = "KNOWLEDGE_GRAPH"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        inference: typing.Callable[[], T_Result],
        knowledge_graph: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ResearchScienceSearchFieldOfStudyInfoClassificationSource.UNKNOWN:
            return unknown()
        if self is ResearchScienceSearchFieldOfStudyInfoClassificationSource.INFERENCE:
            return inference()
        if self is ResearchScienceSearchFieldOfStudyInfoClassificationSource.KNOWLEDGE_GRAPH:
            return knowledge_graph()
