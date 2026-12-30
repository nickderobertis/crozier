

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class EmbeddingUsagePeriodKind(enum.StrEnum):
    FREE = "free"
    PAID = "paid"

    def visit(self, free: typing.Callable[[], T_Result], paid: typing.Callable[[], T_Result]) -> T_Result:
        if self is EmbeddingUsagePeriodKind.FREE:
            return free()
        if self is EmbeddingUsagePeriodKind.PAID:
            return paid()
