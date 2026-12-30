

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TrawlerHostBucketDataUrlListRequestType(enum.StrEnum):
    """
    The type of the request (low latency vs. high throughput)
    """

    HIGH_THROUGHPUT = "HIGH_THROUGHPUT"
    LOW_LATENCY = "LOW_LATENCY"
    LATENCY_SENSITIVE = "LATENCY_SENSITIVE"
    NUM_REQUEST_TYPES = "NUM_REQUEST_TYPES"

    def visit(
        self,
        high_throughput: typing.Callable[[], T_Result],
        low_latency: typing.Callable[[], T_Result],
        latency_sensitive: typing.Callable[[], T_Result],
        num_request_types: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TrawlerHostBucketDataUrlListRequestType.HIGH_THROUGHPUT:
            return high_throughput()
        if self is TrawlerHostBucketDataUrlListRequestType.LOW_LATENCY:
            return low_latency()
        if self is TrawlerHostBucketDataUrlListRequestType.LATENCY_SENSITIVE:
            return latency_sensitive()
        if self is TrawlerHostBucketDataUrlListRequestType.NUM_REQUEST_TYPES:
            return num_request_types()
