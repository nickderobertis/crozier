

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ModelCapability(enum.StrEnum):
    IMAGE_IN = "image_in"
    VIDEO_IN = "video_in"
    THINKING = "thinking"
    ALWAYS_THINKING = "always_thinking"

    def visit(
        self,
        image_in: typing.Callable[[], T_Result],
        video_in: typing.Callable[[], T_Result],
        thinking: typing.Callable[[], T_Result],
        always_thinking: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ModelCapability.IMAGE_IN:
            return image_in()
        if self is ModelCapability.VIDEO_IN:
            return video_in()
        if self is ModelCapability.THINKING:
            return thinking()
        if self is ModelCapability.ALWAYS_THINKING:
            return always_thinking()
