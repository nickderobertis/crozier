

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutoClipsNewClipsEventPayloadEvent(enum.StrEnum):
    AUTO_CLIPS_NEW_CLIPS = "auto_clips.new_clips"

    def visit(self, auto_clips_new_clips: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutoClipsNewClipsEventPayloadEvent.AUTO_CLIPS_NEW_CLIPS:
            return auto_clips_new_clips()
