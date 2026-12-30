

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOverridesFullPageAsImage(enum.StrEnum):
    """
    For Pages only: explicitly specify whether or not this page should be rendered fully as an image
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
        if self is GoodocOverridesFullPageAsImage.LEAVE_ALONE:
            return leave_alone()
        if self is GoodocOverridesFullPageAsImage.FORCE_TRUE:
            return force_true()
        if self is GoodocOverridesFullPageAsImage.FORCE_FALSE:
            return force_false()
