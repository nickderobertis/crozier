

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ReturnCreatedClientStatus(enum.StrEnum):
    OK = "ok"
    ERROR = "error"

    def visit(self, ok: typing.Callable[[], T_Result], error: typing.Callable[[], T_Result]) -> T_Result:
        if self is ReturnCreatedClientStatus.OK:
            return ok()
        if self is ReturnCreatedClientStatus.ERROR:
            return error()
