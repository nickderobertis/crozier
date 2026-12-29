

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AutoClipsErrorPayloadEvent(enum.StrEnum):
    AUTO_CLIPS_ERROR = "auto_clips.error"

    def visit(self, auto_clips_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is AutoClipsErrorPayloadEvent.AUTO_CLIPS_ERROR:
            return auto_clips_error()
