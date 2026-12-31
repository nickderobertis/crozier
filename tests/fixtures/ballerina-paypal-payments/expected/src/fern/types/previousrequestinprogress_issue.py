

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class PreviousrequestinprogressIssue(enum.StrEnum):
    PREVIOUS_REQUEST_IN_PROGRESS = "PREVIOUS_REQUEST_IN_PROGRESS"

    def visit(self, previous_request_in_progress: typing.Callable[[], T_Result]) -> T_Result:
        if self is PreviousrequestinprogressIssue.PREVIOUS_REQUEST_IN_PROGRESS:
            return previous_request_in_progress()
