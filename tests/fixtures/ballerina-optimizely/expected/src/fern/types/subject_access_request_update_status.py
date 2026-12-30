

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubjectAccessRequestUpdateStatus(enum.StrEnum):
    """
    Status of the Subject Access Request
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
        if self is SubjectAccessRequestUpdateStatus.PENDING:
            return pending()
        if self is SubjectAccessRequestUpdateStatus.PROCESSING:
            return processing()
        if self is SubjectAccessRequestUpdateStatus.COMPLETED:
            return completed()
        if self is SubjectAccessRequestUpdateStatus.FAILURE:
            return failure()
