

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EnrollmentResponseDataCycleStatus(enum.StrEnum):
    """
    Current cycle state
    """

    PENDING = "PENDING"
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is EnrollmentResponseDataCycleStatus.PENDING:
            return pending()
        if self is EnrollmentResponseDataCycleStatus.IN_PROGRESS:
            return in_progress()
        if self is EnrollmentResponseDataCycleStatus.COMPLETED:
            return completed()
