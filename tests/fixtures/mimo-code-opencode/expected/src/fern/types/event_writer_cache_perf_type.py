

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EventWriterCachePerfType(enum.StrEnum):
    WRITER_CACHE_PERF = "writer.cache_perf"

    def visit(self, writer_cache_perf: typing.Callable[[], T_Result]) -> T_Result:
        if self is EventWriterCachePerfType.WRITER_CACHE_PERF:
            return writer_cache_perf()
