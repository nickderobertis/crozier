

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RenderVideoClipCompletePayloadEvent(enum.StrEnum):
    RENDER_VIDEO_CLIP_COMPLETE = "render_video_clip.complete"

    def visit(self, render_video_clip_complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is RenderVideoClipCompletePayloadEvent.RENDER_VIDEO_CLIP_COMPLETE:
            return render_video_clip_complete()
