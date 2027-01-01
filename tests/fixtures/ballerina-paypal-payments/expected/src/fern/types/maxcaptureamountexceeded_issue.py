

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MaxcaptureamountexceededIssue(enum.StrEnum):
    MAX_CAPTURE_AMOUNT_EXCEEDED = "MAX_CAPTURE_AMOUNT_EXCEEDED"

    def visit(self, max_capture_amount_exceeded: typing.Callable[[], T_Result]) -> T_Result:
        if self is MaxcaptureamountexceededIssue.MAX_CAPTURE_AMOUNT_EXCEEDED:
            return max_capture_amount_exceeded()
