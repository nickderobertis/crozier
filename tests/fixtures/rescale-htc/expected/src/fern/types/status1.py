

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Status1(enum.StrEnum):
    ACTIVE = "ACTIVE"
    PENDING = "PENDING"

    def visit(self, active: typing.Callable[[], T_Result], pending: typing.Callable[[], T_Result]) -> T_Result:
        if self is Status1.ACTIVE:
            return active()
        if self is Status1.PENDING:
            return pending()
