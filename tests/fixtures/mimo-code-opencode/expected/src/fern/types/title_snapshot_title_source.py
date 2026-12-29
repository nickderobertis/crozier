

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TitleSnapshotTitleSource(enum.StrEnum):
    FALLBACK = "fallback"
    GENERATED = "generated"
    USER = "user"

    def visit(
        self,
        fallback: typing.Callable[[], T_Result],
        generated: typing.Callable[[], T_Result],
        user: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TitleSnapshotTitleSource.FALLBACK:
            return fallback()
        if self is TitleSnapshotTitleSource.GENERATED:
            return generated()
        if self is TitleSnapshotTitleSource.USER:
            return user()
