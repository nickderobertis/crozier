

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestStatus(enum.StrEnum):
    """
    The status of the Subject Access Request.
    """

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILURE = "failure"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        processing: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        failure: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SubjectAccessRequestStatus.PENDING:
            return pending()
        if self is SubjectAccessRequestStatus.PROCESSING:
            return processing()
        if self is SubjectAccessRequestStatus.COMPLETED:
            return completed()
        if self is SubjectAccessRequestStatus.FAILURE:
            return failure()
