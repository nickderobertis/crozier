

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy(enum.StrEnum):
    CACHED = "cached"
    TTL = "ttl"

    def visit(self, cached: typing.Callable[[], T_Result], ttl: typing.Callable[[], T_Result]) -> T_Result:
        if self is ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy.CACHED:
            return cached()
        if self is ListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsGetRequestStatusRefreshPolicy.TTL:
            return ttl()
