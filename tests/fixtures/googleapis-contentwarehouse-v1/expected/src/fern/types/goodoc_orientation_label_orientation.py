

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoodocOrientationLabelOrientation(enum.StrEnum):
    ORIENTATION_PAGE_UP = "ORIENTATION_PAGE_UP"
    ORIENTATION_PAGE_RIGHT = "ORIENTATION_PAGE_RIGHT"
    ORIENTATION_PAGE_DOWN = "ORIENTATION_PAGE_DOWN"
    ORIENTATION_PAGE_LEFT = "ORIENTATION_PAGE_LEFT"

    def visit(
        self,
        orientation_page_up: typing.Callable[[], T_Result],
        orientation_page_right: typing.Callable[[], T_Result],
        orientation_page_down: typing.Callable[[], T_Result],
        orientation_page_left: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoodocOrientationLabelOrientation.ORIENTATION_PAGE_UP:
            return orientation_page_up()
        if self is GoodocOrientationLabelOrientation.ORIENTATION_PAGE_RIGHT:
            return orientation_page_right()
        if self is GoodocOrientationLabelOrientation.ORIENTATION_PAGE_DOWN:
            return orientation_page_down()
        if self is GoodocOrientationLabelOrientation.ORIENTATION_PAGE_LEFT:
            return orientation_page_left()
