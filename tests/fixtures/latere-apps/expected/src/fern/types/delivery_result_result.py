

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class DeliveryResultResult(enum.StrEnum):
    PROCESSED = "processed"
    DUPLICATE = "duplicate"
    IGNORED = "ignored"

    def visit(
        self,
        processed: typing.Callable[[], T_Result],
        duplicate: typing.Callable[[], T_Result],
        ignored: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is DeliveryResultResult.PROCESSED:
            return processed()
        if self is DeliveryResultResult.DUPLICATE:
            return duplicate()
        if self is DeliveryResultResult.IGNORED:
            return ignored()
