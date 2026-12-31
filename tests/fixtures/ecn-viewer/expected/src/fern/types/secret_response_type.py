

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SecretResponseType(enum.StrEnum):
    OPAQUE = "Opaque"
    TLS = "tls"

    def visit(self, opaque: typing.Callable[[], T_Result], tls: typing.Callable[[], T_Result]) -> T_Result:
        if self is SecretResponseType.OPAQUE:
            return opaque()
        if self is SecretResponseType.TLS:
            return tls()
