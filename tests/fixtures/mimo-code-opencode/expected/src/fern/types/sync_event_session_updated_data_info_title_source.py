

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SyncEventSessionUpdatedDataInfoTitleSource(enum.StrEnum):
    FALLBACK = "fallback"
    GENERATED = "generated"
    USER = "user"

    def visit(
        self,
        fallback: typing.Callable[[], T_Result],
        generated: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is SyncEventSessionUpdatedDataInfoTitleSource.FALLBACK:
            return fallback()
        if self is SyncEventSessionUpdatedDataInfoTitleSource.GENERATED:
            return generated()
        if self is SyncEventSessionUpdatedDataInfoTitleSource.USER:
            return user()
