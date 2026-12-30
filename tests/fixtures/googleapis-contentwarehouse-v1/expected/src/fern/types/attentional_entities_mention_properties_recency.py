

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AttentionalEntitiesMentionPropertiesRecency(enum.StrEnum):
    """
    Estimates the recency of the mention. This is internally computed at runtime on a turn-by-turn basis.
    """

    RECENCY_UNSPECIFIED = "RECENCY_UNSPECIFIED"
    MOST_RECENT_TURN = "MOST_RECENT_TURN"

    def visit(
        self, recency_unspecified: typing.Callable[[], T_Result], most_recent_turn: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is AttentionalEntitiesMentionPropertiesRecency.RECENCY_UNSPECIFIED:
            return recency_unspecified()
        if self is AttentionalEntitiesMentionPropertiesRecency.MOST_RECENT_TURN:
            return most_recent_turn()
