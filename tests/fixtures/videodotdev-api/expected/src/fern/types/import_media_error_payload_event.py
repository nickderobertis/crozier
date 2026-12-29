

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImportMediaErrorPayloadEvent(enum.StrEnum):
    MEDIA_ERROR = "media.error"

    def visit(self, media_error: typing.Callable[[], T_Result]) -> T_Result:
        if self is ImportMediaErrorPayloadEvent.MEDIA_ERROR:
            return media_error()
