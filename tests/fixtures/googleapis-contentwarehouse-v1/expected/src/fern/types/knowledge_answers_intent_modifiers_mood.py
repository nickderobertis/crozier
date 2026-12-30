

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KnowledgeAnswersIntentModifiersMood(enum.StrEnum):
    """
    Since there's only IMPERATIVE, consider using Marker.command instead.
    """

    UNKNOWN_MOOD = "UNKNOWN_MOOD"
    IMPERATIVE = "IMPERATIVE"

    def visit(self, unknown_mood: typing.Callable[[], T_Result], imperative: typing.Callable[[], T_Result]) -> T_Result:
        if self is KnowledgeAnswersIntentModifiersMood.UNKNOWN_MOOD:
            return unknown_mood()
        if self is KnowledgeAnswersIntentModifiersMood.IMPERATIVE:
            return imperative()
