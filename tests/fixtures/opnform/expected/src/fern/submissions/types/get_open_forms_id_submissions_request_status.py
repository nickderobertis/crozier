

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GetOpenFormsIdSubmissionsRequestStatus(enum.StrEnum):
    COMPLETED = "completed"
    PARTIAL = "partial"
    ALL = "all"

    def visit(
        self,
        completed: typing.Callable[[], T_Result],
        partial: typing.Callable[[], T_Result],
        all_: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GetOpenFormsIdSubmissionsRequestStatus.COMPLETED:
            return completed()
        if self is GetOpenFormsIdSubmissionsRequestStatus.PARTIAL:
            return partial()
        if self is GetOpenFormsIdSubmissionsRequestStatus.ALL:
            return all_()
