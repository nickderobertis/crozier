

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxcapturecountexceededIssue(enum.StrEnum):
    MAX_CAPTURE_COUNT_EXCEEDED = "MAX_CAPTURE_COUNT_EXCEEDED"

    def visit(self, max_capture_count_exceeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is MaxcapturecountexceededIssue.MAX_CAPTURE_COUNT_EXCEEDED:
            return max_capture_count_exceeded()
