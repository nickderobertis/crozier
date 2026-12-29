

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class GlobalSessionTitleSource(enum.StrEnum):
    FALLBACK = "fallback"
    GENERATED = "generated"
    USER = "user"

    def visit(
        self,
        fallback: typing.Callable[[], T_Result],
        generated: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is GlobalSessionTitleSource.FALLBACK:
            return fallback()
        if self is GlobalSessionTitleSource.GENERATED:
            return generated()
        if self is GlobalSessionTitleSource.USER:
            return user()
