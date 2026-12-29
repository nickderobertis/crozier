

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThrottleLimitType(enum.StrEnum):
    REQUEST_COUNT_LIMIT = "RequestCountLimit"
    BANDWIDTH_LIMIT = "BandwidthLimit"

    def visit(
        self, request_count_limit: typing.Callable[[], T_Result], bandwidth_limit: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is ThrottleLimitType.REQUEST_COUNT_LIMIT:
            return request_count_limit()
        if self is ThrottleLimitType.BANDWIDTH_LIMIT:
            return bandwidth_limit()
