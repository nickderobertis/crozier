

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class WebResponseStatus(enum.StrEnum):
    SUCCESS = "success"
    ERROR = "error"
    REDIRECT = "redirect"

    def visit(
        self,
        success: typing.Callable[[], T_Result],
        error: typing.Callable[[], T_Result],
        redirect: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is WebResponseStatus.SUCCESS:
            return success()
        if self is WebResponseStatus.ERROR:
            return error()
        if self is WebResponseStatus.REDIRECT:
            return redirect()
