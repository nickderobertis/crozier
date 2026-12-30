

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Status(enum.StrEnum):
    READY = "READY"
    PENDING = "PENDING"

    def visit(self, ready: typing.Callable[[], T_Result], pending: typing.Callable[[], T_Result]) -> T_Result:
        if self is Status.READY:
            return ready()
        if self is Status.PENDING:
            return pending()
