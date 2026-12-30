

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SubsonicResponseSubsonicResponseStatus(enum.StrEnum):
    OK = "ok"
    FAILED = "failed"

    def visit(self, ok: typing.Callable[[], T_Result], failed: typing.Callable[[], T_Result]) -> T_Result:
        if self is SubsonicResponseSubsonicResponseStatus.OK:
            return ok()
        if self is SubsonicResponseSubsonicResponseStatus.FAILED:
            return failed()
