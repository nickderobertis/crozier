

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class TlsaType(enum.StrEnum):
    TLSA = "TLSA"

    def visit(self, tlsa: typing.Callable[[], T_Result]) -> T_Result:
        if self is TlsaType.TLSA:
            return tlsa()
