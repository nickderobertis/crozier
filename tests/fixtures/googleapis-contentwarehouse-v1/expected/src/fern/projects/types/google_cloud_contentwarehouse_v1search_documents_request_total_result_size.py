

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize(enum.StrEnum):
    """
    Controls if the search document request requires the return of a total size of matched documents. See SearchDocumentsResponse.total_size.
    """

    TOTAL_RESULT_SIZE_UNSPECIFIED = "TOTAL_RESULT_SIZE_UNSPECIFIED"
    ESTIMATED_SIZE = "ESTIMATED_SIZE"
    ACTUAL_SIZE = "ACTUAL_SIZE"

    def visit(
        self,
        total_result_size_unspecified: typing.Callable[[], T_Result],
        estimated_size: typing.Callable[[], T_Result],
        actual_size: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize.TOTAL_RESULT_SIZE_UNSPECIFIED:
            return total_result_size_unspecified()
        if self is GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize.ESTIMATED_SIZE:
            return estimated_size()
        if self is GoogleCloudContentwarehouseV1SearchDocumentsRequestTotalResultSize.ACTUAL_SIZE:
            return actual_size()
