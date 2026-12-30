

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MirrorAxis(enum.StrEnum):
    """
    Axis to mirror along
    """

    HORIZONTAL = "horizontal"
    VERTICAL = "vertical"

    def visit(self, horizontal: typing.Callable[[], T_Result], vertical: typing.Callable[[], T_Result]) -> T_Result:
        if self is MirrorAxis.HORIZONTAL:
            return horizontal()
        if self is MirrorAxis.VERTICAL:
            return vertical()
