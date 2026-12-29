

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Status(enum.StrEnum):
    OK = "OK"
    DENIED = "DENIED"
    DENIED_PERMANENT = "DENIED_PERMANENT"
    ERROR = "ERROR"
    NOINFO = "NOINFO"

    def visit(
        self,
        ok: typing.Callable[[], T_Result],
        denied: typing.Callable[[], T_Result],
        denied_permanent: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        noinfo: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Status.OK:
            return ok()
        if self is Status.DENIED:
            return denied()
        if self is Status.DENIED_PERMANENT:
            return denied_permanent()
        if self is Status.ERROR:
            return error()
        if self is Status.NOINFO:
            return noinfo()
