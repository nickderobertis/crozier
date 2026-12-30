

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AssetEditAction(enum.StrEnum):
    """
    Type of edit action to perform
    """

    CROP = "crop"
    ROTATE = "rotate"
    MIRROR = "mirror"

    def visit(
        self,
        crop: typing.Callable[[], T_Result],
        rotate: typing.Callable[[], T_Result],
        mirror: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AssetEditAction.CROP:
            return crop()
        if self is AssetEditAction.ROTATE:
            return rotate()
        if self is AssetEditAction.MIRROR:
            return mirror()
