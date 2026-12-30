

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingActionRequestAction(enum.StrEnum):
    PAUSE = "pause"
    RESUME = "resume"
    RUN = "run"
    RETRY = "retry"
    RECONCILE = "reconcile"
    PREVIEW_CHUNKING = "preview_chunking"
    ENABLE_CHUNKING = "enable_chunking"

    def visit(
        self,
        pause: typing.Callable[[], T_Result],
        resume: typing.Callable[[], T_Result],
        run: typing.Callable[[], T_Result],
        retry: typing.Callable[[], T_Result],
        reconcile: typing.Callable[[], T_Result],
        preview_chunking: typing.Callable[[], T_Result],
        enable_chunking: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbeddingActionRequestAction.PAUSE:
            return pause()
        if self is EmbeddingActionRequestAction.RESUME:
            return resume()
        if self is EmbeddingActionRequestAction.RUN:
            return run()
        if self is EmbeddingActionRequestAction.RETRY:
            return retry()
        if self is EmbeddingActionRequestAction.RECONCILE:
            return reconcile()
        if self is EmbeddingActionRequestAction.PREVIEW_CHUNKING:
            return preview_chunking()
        if self is EmbeddingActionRequestAction.ENABLE_CHUNKING:
            return enable_chunking()
