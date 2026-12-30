

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InterceptorMode(enum.StrEnum):
    ENFORCE = "enforce"
    AUDIT = "audit"

    def visit(self, enforce: typing.Callable[[], T_Result], audit: typing.Callable[[], T_Result]) -> T_Result:
        if self is InterceptorMode.ENFORCE:
            return enforce()
        if self is InterceptorMode.AUDIT:
            return audit()
