

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class NlpSemanticParsingRelatedEntityComposedFromRelation(enum.StrEnum):
    """
    Denotes whether or not the related entity composes a compound entity together with other related entities.
    """

    NONE_COMPOSED_FROM = "NONE_COMPOSED_FROM"
    COMPOSED_FROM = "COMPOSED_FROM"

    def visit(
        self, none_composed_from: typing.Callable[[], T_Result], composed_from: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is NlpSemanticParsingRelatedEntityComposedFromRelation.NONE_COMPOSED_FROM:
            return none_composed_from()
        if self is NlpSemanticParsingRelatedEntityComposedFromRelation.COMPOSED_FROM:
            return composed_from()
