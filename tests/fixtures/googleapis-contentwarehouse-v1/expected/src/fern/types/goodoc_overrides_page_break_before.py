

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOverridesPageBreakBefore(enum.StrEnum):
    """
    For blocks: explicitly specify whether or not this block should get a page-break before it.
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
        if self is GoodocOverridesPageBreakBefore.LEAVE_ALONE:
            return leave_alone()
        if self is GoodocOverridesPageBreakBefore.FORCE_TRUE:
            return force_true()
        if self is GoodocOverridesPageBreakBefore.FORCE_FALSE:
            return force_false()
