

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class FactVerdict(enum.StrEnum):
    SUPPORTED = "supported"
    UNSUPPORTED = "unsupported"
    OVERSTATED = "overstated"

    def visit(
        self,
        supported: typing.Callable[[], T_Result],
        unsupported: typing.Callable[[], T_Result],
        overstated: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is FactVerdict.SUPPORTED:
            return supported()
        if self is FactVerdict.UNSUPPORTED:
            return unsupported()
        if self is FactVerdict.OVERSTATED:
            return overstated()
