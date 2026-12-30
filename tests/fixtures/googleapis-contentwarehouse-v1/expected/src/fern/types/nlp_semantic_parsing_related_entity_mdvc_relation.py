

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingRelatedEntityMdvcRelation(enum.StrEnum):
    """
    The mdvc relation with the related mid.
    """

    NO_MDVC = "NO_MDVC"
    GENERALIZATION_OF = "GENERALIZATION_OF"
    SPECIALIZATION_OF = "SPECIALIZATION_OF"
    HAS_DIMENSION_VALUE = "HAS_DIMENSION_VALUE"
    IS_DIMENSION_OF = "IS_DIMENSION_OF"

    def visit(
        self,
        no_mdvc: typing.Callable[[], T_Result],
        generalization_of: typing.Callable[[], T_Result],
        specialization_of: typing.Callable[[], T_Result],
        has_dimension_value: typing.Callable[[], T_Result],
        is_dimension_of: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is NlpSemanticParsingRelatedEntityMdvcRelation.NO_MDVC:
            return no_mdvc()
        if self is NlpSemanticParsingRelatedEntityMdvcRelation.GENERALIZATION_OF:
            return generalization_of()
        if self is NlpSemanticParsingRelatedEntityMdvcRelation.SPECIALIZATION_OF:
            return specialization_of()
        if self is NlpSemanticParsingRelatedEntityMdvcRelation.HAS_DIMENSION_VALUE:
            return has_dimension_value()
        if self is NlpSemanticParsingRelatedEntityMdvcRelation.IS_DIMENSION_OF:
            return is_dimension_of()
