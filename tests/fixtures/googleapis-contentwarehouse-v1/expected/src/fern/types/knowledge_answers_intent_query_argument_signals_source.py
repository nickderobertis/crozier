

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentSignalsSource(enum.StrEnum):
    """
    What added this argument.
    """

    ARGUMENT_SOURCE_UNSPECIFIED = "ARGUMENT_SOURCE_UNSPECIFIED"
    ARGUMENT_SOURCE_ASSISTANT_GROUNDING_BOX = "ARGUMENT_SOURCE_ASSISTANT_GROUNDING_BOX"

    def visit(
        self,
        argument_source_unspecified: typing.Callable[[], T_Result],
        argument_source_assistant_grounding_box: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentSignalsSource.ARGUMENT_SOURCE_UNSPECIFIED:
            return argument_source_unspecified()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsSource.ARGUMENT_SOURCE_ASSISTANT_GROUNDING_BOX:
            return argument_source_assistant_grounding_box()
