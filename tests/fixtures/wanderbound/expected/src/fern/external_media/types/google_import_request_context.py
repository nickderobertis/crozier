

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class GoogleImportRequestContext(enum.StrEnum):
    STEP = "step"
    COVER = "cover"

    def visit(self, step: typing.Callable[[], T_Result], cover: typing.Callable[[], T_Result]) -> T_Result:
        if self is GoogleImportRequestContext.STEP:
            return step()
        if self is GoogleImportRequestContext.COVER:
            return cover()
