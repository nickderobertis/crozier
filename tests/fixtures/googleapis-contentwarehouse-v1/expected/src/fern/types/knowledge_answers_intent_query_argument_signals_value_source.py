

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentQueryArgumentSignalsValueSource(enum.StrEnum):
    """
    What added the argument value.
    """

    ARGUMENT_VALUE_SOURCE_UNSPECIFIED = "ARGUMENT_VALUE_SOURCE_UNSPECIFIED"
    ARGUMENT_VALUE_SOURCE_ASSISTANT_GROUNDING_BOX = "ARGUMENT_VALUE_SOURCE_ASSISTANT_GROUNDING_BOX"

    def visit(
        self,
        argument_value_source_unspecified: typing.Callable[[], T_Result],
        argument_value_source_assistant_grounding_box: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersIntentQueryArgumentSignalsValueSource.ARGUMENT_VALUE_SOURCE_UNSPECIFIED:
            return argument_value_source_unspecified()
        if self is KnowledgeAnswersIntentQueryArgumentSignalsValueSource.ARGUMENT_VALUE_SOURCE_ASSISTANT_GROUNDING_BOX:
            return argument_value_source_assistant_grounding_box()
