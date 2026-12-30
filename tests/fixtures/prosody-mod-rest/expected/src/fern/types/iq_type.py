

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class IqType(enum.StrEnum):
    GET = "get"
    SET = "set"
    RESULT = "result"
    ERROR = "error"

    def visit(
        self,
        get: typing.Callable[[], T_Result],
        set_: typing.Callable[[], T_Result],
        result: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is IqType.GET:
            return get()
        if self is IqType.SET:
            return set_()
        if self is IqType.RESULT:
            return result()
        if self is IqType.ERROR:
            return error()
