

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class DirectoryEventReviewRequestAction(enum.StrEnum):
    RETRY = "retry"
    DISMISS = "dismiss"

    def visit(self, retry: typing.Callable[[], T_Result], dismiss: typing.Callable[[], T_Result]) -> T_Result:
        if self is DirectoryEventReviewRequestAction.RETRY:
            return retry()
        if self is DirectoryEventReviewRequestAction.DISMISS:
            return dismiss()
