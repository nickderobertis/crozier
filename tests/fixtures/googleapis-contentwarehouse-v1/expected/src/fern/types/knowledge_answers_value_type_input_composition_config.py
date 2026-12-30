

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersValueTypeInputCompositionConfig(enum.StrEnum):
    """
    When specified on a slot's type, restricts composition based on the enum value. This does not mean anything when the value type is to be interpreted as an output_type.
    """

    UNSPECIFIED_COMPOSITION = "UNSPECIFIED_COMPOSITION"
    ALL_COMPOSITION = "ALL_COMPOSITION"
    PRIMITIVES_ONLY_COMPOSITION = "PRIMITIVES_ONLY_COMPOSITION"
    PRIMITIVES_AND_OPERATORS_OF_PRIMITIVES_COMPOSITION = "PRIMITIVES_AND_OPERATORS_OF_PRIMITIVES_COMPOSITION"
    PRIMITIVES_AND_SEMANTIC_TYPES_COMPOSITION = "PRIMITIVES_AND_SEMANTIC_TYPES_COMPOSITION"

    def visit(
        self,
        unspecified_composition: typing.Callable[[], T_Result],
        all_composition: typing.Callable[[], T_Result],
        primitives_only_composition: typing.Callable[[], T_Result],
        primitives_and_operators_of_primitives_composition: typing.Callable[[], T_Result],
        primitives_and_semantic_types_composition: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KnowledgeAnswersValueTypeInputCompositionConfig.UNSPECIFIED_COMPOSITION:
            return unspecified_composition()
        if self is KnowledgeAnswersValueTypeInputCompositionConfig.ALL_COMPOSITION:
            return all_composition()
        if self is KnowledgeAnswersValueTypeInputCompositionConfig.PRIMITIVES_ONLY_COMPOSITION:
            return primitives_only_composition()
        if self is KnowledgeAnswersValueTypeInputCompositionConfig.PRIMITIVES_AND_OPERATORS_OF_PRIMITIVES_COMPOSITION:
            return primitives_and_operators_of_primitives_composition()
        if self is KnowledgeAnswersValueTypeInputCompositionConfig.PRIMITIVES_AND_SEMANTIC_TYPES_COMPOSITION:
            return primitives_and_semantic_types_composition()
