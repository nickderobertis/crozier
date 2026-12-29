

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RenderVideoClipErrorPayloadEvent(enum.StrEnum):
    RENDER_VIDEO_CLIP_ERROR = "render_video_clip.error"

    def visit(self, render_video_clip_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is RenderVideoClipErrorPayloadEvent.RENDER_VIDEO_CLIP_ERROR:
            return render_video_clip_error()
