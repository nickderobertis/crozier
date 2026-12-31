

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class MigrationMode(enum.StrEnum):
    IN_PROGRESS = "inProgress"
    COMPLETED = "completed"
    UNKNOWN_FUTURE_VALUE = "unknownFutureValue"

    def visit(
        self,
        in_progress: typing.Callable[[], T_Result],
        completed: typing.Callable[[], T_Result],
        unknown_future_value: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is MigrationMode.IN_PROGRESS:
            return in_progress()
        if self is MigrationMode.COMPLETED:
            return completed()
        if self is MigrationMode.UNKNOWN_FUTURE_VALUE:
            return unknown_future_value()
