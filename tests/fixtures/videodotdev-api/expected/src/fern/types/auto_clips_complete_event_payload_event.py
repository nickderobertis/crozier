

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutoClipsCompleteEventPayloadEvent(enum.StrEnum):
    AUTO_CLIPS_COMPLETE = "auto_clips.complete"

    def visit(self, auto_clips_complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutoClipsCompleteEventPayloadEvent.AUTO_CLIPS_COMPLETE:
            return auto_clips_complete()
