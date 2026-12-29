

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RenderVideoCropAspectRatio(enum.StrEnum):
    ONE1 = "1:1"
    FOUR3 = "4:3"
    THREE4 = "3:4"
    FOUR5 = "4:5"
    FIVE4 = "5:4"
    NINE16 = "9:16"

    def visit(
        self,
        one1: typing.Callable[[], T_Result],
        four3: typing.Callable[[], T_Result],
        three4: typing.Callable[[], T_Result],
        four5: typing.Callable[[], T_Result],
        five4: typing.Callable[[], T_Result],
        nine16: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RenderVideoCropAspectRatio.ONE1:
            return one1()
        if self is RenderVideoCropAspectRatio.FOUR3:
            return four3()
        if self is RenderVideoCropAspectRatio.THREE4:
            return three4()
        if self is RenderVideoCropAspectRatio.FOUR5:
            return four5()
        if self is RenderVideoCropAspectRatio.FIVE4:
            return five4()
        if self is RenderVideoCropAspectRatio.NINE16:
            return nine16()
