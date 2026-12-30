

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class RenderStage(enum.StrEnum):
    QUEUED = "queued"
    UPLOADING = "uploading"
    READY = "ready"
    ERROR = "error"

    def visit(
        self,
        queued: typing.Callable[[], T_Result],
        uploading: typing.Callable[[], T_Result],
        ready: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is RenderStage.QUEUED:
            return queued()
        if self is RenderStage.UPLOADING:
            return uploading()
        if self is RenderStage.READY:
            return ready()
        if self is RenderStage.ERROR:
            return error()
