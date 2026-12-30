

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingStatus(enum.StrEnum):
    INITIALIZING = "initializing"
    PROCESSING = "processing"
    CURRENT = "current"
    PENDING = "pending"
    PAUSED = "paused"
    QUOTA_EXHAUSTED = "quota_exhausted"
    NEEDS_ATTENTION = "needs_attention"
    REMOVED = "removed"

    def visit(
        self,
        initializing: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        current: typing.Callable[[], T_Result],
        pending: typing.Callable[[], T_Result],
        paused: typing.Callable[[], T_Result],
        quota_exhausted: typing.Callable[[], T_Result],
        needs_attention: typing.Callable[[], T_Result],
        removed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EmbeddingStatus.INITIALIZING:
            return initializing()
        if self is EmbeddingStatus.PROCESSING:
            return processing()
        if self is EmbeddingStatus.CURRENT:
            return current()
        if self is EmbeddingStatus.PENDING:
            return pending()
        if self is EmbeddingStatus.PAUSED:
            return paused()
        if self is EmbeddingStatus.QUOTA_EXHAUSTED:
            return quota_exhausted()
        if self is EmbeddingStatus.NEEDS_ATTENTION:
            return needs_attention()
        if self is EmbeddingStatus.REMOVED:
            return removed()
