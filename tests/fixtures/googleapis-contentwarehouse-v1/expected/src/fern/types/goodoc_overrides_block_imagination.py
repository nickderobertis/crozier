

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOverridesBlockImagination(enum.StrEnum):
    """
    For text blocks only: do not allow this block to be turned into an image when rendering, even if your algorithms want to do so:
    """

    LEAVE_ALONE = "LEAVE_ALONE"
    FORCE_TRUE = "FORCE_TRUE"
    FORCE_FALSE = "FORCE_FALSE"

    def visit(
        self,
        leave_alone: typing.Callable[[], T_Result],
        force_true: typing.Callable[[], T_Result],
        force_false: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOverridesBlockImagination.LEAVE_ALONE:
            return leave_alone()
        if self is GoodocOverridesBlockImagination.FORCE_TRUE:
            return force_true()
        if self is GoodocOverridesBlockImagination.FORCE_FALSE:
            return force_false()
