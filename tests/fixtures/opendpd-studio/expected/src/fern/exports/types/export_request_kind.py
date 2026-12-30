

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class ExportRequestKind(enum.StrEnum):
    FULL = "full"
    SHARE = "share"

    def visit(self, full: typing.Callable[[], T_Result], share: typing.Callable[[], T_Result]) -> T_Result:
        if self is ExportRequestKind.FULL:
            return full()
        if self is ExportRequestKind.SHARE:
            return share()
