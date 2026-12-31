

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DfspStateStatusEnum(enum.StrEnum):
    """
    Indicates the current status of the state.
    """

    PENDING = "pending"
    IN_PROGRESS = "inProgress"
    COMPLETED = "completed"
    IN_ERROR = "inError"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        in_error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DfspStateStatusEnum.PENDING:
            return pending()
        if self is DfspStateStatusEnum.IN_PROGRESS:
            return in_progress()
        if self is DfspStateStatusEnum.COMPLETED:
            return completed()
        if self is DfspStateStatusEnum.IN_ERROR:
            return in_error()
