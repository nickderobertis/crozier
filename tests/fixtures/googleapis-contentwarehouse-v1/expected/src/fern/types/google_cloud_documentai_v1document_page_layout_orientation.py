

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudDocumentaiV1DocumentPageLayoutOrientation(enum.StrEnum):
    """
    Detected orientation for the Layout.
    """

    ORIENTATION_UNSPECIFIED = "ORIENTATION_UNSPECIFIED"
    PAGE_UP = "PAGE_UP"
    PAGE_RIGHT = "PAGE_RIGHT"
    PAGE_DOWN = "PAGE_DOWN"
    PAGE_LEFT = "PAGE_LEFT"

    def visit(
        self,
        orientation_unspecified: typing.Callable[[], T_Result],
        page_up: typing.Callable[[], T_Result],
        page_right: typing.Callable[[], T_Result],
        page_down: typing.Callable[[], T_Result],
        page_left: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudDocumentaiV1DocumentPageLayoutOrientation.ORIENTATION_UNSPECIFIED:
            return orientation_unspecified()
        if self is GoogleCloudDocumentaiV1DocumentPageLayoutOrientation.PAGE_UP:
            return page_up()
        if self is GoogleCloudDocumentaiV1DocumentPageLayoutOrientation.PAGE_RIGHT:
            return page_right()
        if self is GoogleCloudDocumentaiV1DocumentPageLayoutOrientation.PAGE_DOWN:
            return page_down()
        if self is GoogleCloudDocumentaiV1DocumentPageLayoutOrientation.PAGE_LEFT:
            return page_left()
