

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocWordWritingDirection(enum.StrEnum):
    """
    Writing direction for this word.
    """

    WRITING_DIRECTION_LEFT_TO_RIGHT = "WRITING_DIRECTION_LEFT_TO_RIGHT"
    WRITING_DIRECTION_RIGHT_TO_LEFT = "WRITING_DIRECTION_RIGHT_TO_LEFT"
    WRITING_DIRECTION_TOP_TO_BOTTOM = "WRITING_DIRECTION_TOP_TO_BOTTOM"

    def visit(
        self,
        writing_direction_left_to_right: typing.Callable[[], T_Result],
        writing_direction_right_to_left: typing.Callable[[], T_Result],
        writing_direction_top_to_bottom: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocWordWritingDirection.WRITING_DIRECTION_LEFT_TO_RIGHT:
            return writing_direction_left_to_right()
        if self is GoodocWordWritingDirection.WRITING_DIRECTION_RIGHT_TO_LEFT:
            return writing_direction_right_to_left()
        if self is GoodocWordWritingDirection.WRITING_DIRECTION_TOP_TO_BOTTOM:
            return writing_direction_top_to_bottom()
