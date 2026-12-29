

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetUsersUserIdWorkoutsRequestStatus(enum.StrEnum):
    IN_PROGRESS = "IN_PROGRESS"
    COMPLETED = "COMPLETED"
    ABANDONED = "ABANDONED"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        abandoned: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetUsersUserIdWorkoutsRequestStatus.IN_PROGRESS:
            return in_progress()
        if self is GetUsersUserIdWorkoutsRequestStatus.COMPLETED:
            return completed()
        if self is GetUsersUserIdWorkoutsRequestStatus.ABANDONED:
            return abandoned()
