

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class OperationStatus(enum.StrEnum):
    PENDING = "pending"
    IN_FLIGHT = "in-flight"
    DONE = "done"
    FAILED = "failed"

    def visit(
        self,
        pending: typing.Callable[[], T_Result],
        in_flight: typing.Callable[[], T_Result],
        done: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is OperationStatus.PENDING:
            return pending()
        if self is OperationStatus.IN_FLIGHT:
            return in_flight()
        if self is OperationStatus.DONE:
            return done()
        if self is OperationStatus.FAILED:
            return failed()
