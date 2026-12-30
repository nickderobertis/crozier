

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FormSize(enum.StrEnum):
    SM = "sm"
    MD = "md"
    LG = "lg"

    def visit(
        self, sm: typing.Callable[[], T_Result], md: typing.Callable[[], T_Result], lg: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is FormSize.SM:
            return sm()
        if self is FormSize.MD:
            return md()
        if self is FormSize.LG:
            return lg()
