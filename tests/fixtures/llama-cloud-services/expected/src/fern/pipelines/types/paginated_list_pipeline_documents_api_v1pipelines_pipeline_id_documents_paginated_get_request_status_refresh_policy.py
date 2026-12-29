

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy(
    enum.StrEnum
):
    CACHED = "cached"
    TTL = "ttl"

    def visit(self, cached: typing.Callable[[], T_Result], ttl: typing.Callable[[], T_Result]) -> T_Result:
        if (
            self
            is PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy.CACHED
        ):
            return cached()
        if (
            self
            is PaginatedListPipelineDocumentsApiV1PipelinesPipelineIdDocumentsPaginatedGetRequestStatusRefreshPolicy.TTL
        ):
            return ttl()
