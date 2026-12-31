

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TransportProfileMode(enum.StrEnum):
    PREFER = "prefer"
    ONLY = "only"
    FALLBACK = "fallback"

    def visit(
        self,
        prefer: typing.Callable[[], T_Result],
        only: typing.Callable[[], T_Result],
        fallback: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is TransportProfileMode.PREFER:
            return prefer()
        if self is TransportProfileMode.ONLY:
            return only()
        if self is TransportProfileMode.FALLBACK:
            return fallback()
