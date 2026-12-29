

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoMediaOverviewOrientation(enum.StrEnum):
    """
    The orientation is annotated based on the final displayed resolution of the video file. A video will be labelled PORTRAIT whenever the height is greater than the width. The orientation is only labelled UNKNOWN in the case that the video stream had some transformation that was not a rotation in the video stream.
    """

    ORIENTATION_UNKNOWN = "ORIENTATION_UNKNOWN"
    ORIENTATION_PORTRAIT = "ORIENTATION_PORTRAIT"
    ORIENTATION_LANDSCAPE = "ORIENTATION_LANDSCAPE"

    def visit(
        self,
        orientation_unknown: typing.Callable[[], T_Result],
        orientation_portrait: typing.Callable[[], T_Result],
        orientation_landscape: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is VideoMediaOverviewOrientation.ORIENTATION_UNKNOWN:
            return orientation_unknown()
        if self is VideoMediaOverviewOrientation.ORIENTATION_PORTRAIT:
            return orientation_portrait()
        if self is VideoMediaOverviewOrientation.ORIENTATION_LANDSCAPE:
            return orientation_landscape()
