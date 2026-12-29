

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class VideoPropsType(enum.StrEnum):
    VIDEO = "video"

    def visit(self, video: typing.Callable[[], T_Result]) -> T_Result:
        if self is VideoPropsType.VIDEO:
            return video()
