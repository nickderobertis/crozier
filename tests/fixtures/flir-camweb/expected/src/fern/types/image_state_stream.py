

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ImageStateStream(enum.StrEnum):
    LIVE = "LIVE"
    FREEZE = "FREEZE"
    SNAPSHOT = "SNAPSHOT"

    def visit(
        self,
        live: typing.Callable[[], T_Result],
        freeze: typing.Callable[[], T_Result],
        snapshot: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ImageStateStream.LIVE:
            return live()
        if self is ImageStateStream.FREEZE:
            return freeze()
        if self is ImageStateStream.SNAPSHOT:
            return snapshot()
