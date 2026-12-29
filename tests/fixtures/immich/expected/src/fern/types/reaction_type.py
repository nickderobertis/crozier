

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReactionType(enum.StrEnum):
    """
    Reaction type
    """

    COMMENT = "comment"
    LIKE = "like"

    def visit(self, comment: typing.Callable[[], T_Result], like: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReactionType.COMMENT:
            return comment()
        if self is ReactionType.LIKE:
            return like()
