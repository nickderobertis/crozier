

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportMediaCompletePayloadEvent(enum.StrEnum):
    MEDIA_COMPLETE = "media.complete"

    def visit(self, media_complete: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImportMediaCompletePayloadEvent.MEDIA_COMPLETE:
            return media_complete()
