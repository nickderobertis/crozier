

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class SecretListResponseSecretsItemType(enum.StrEnum):
    OPAQUE = "Opaque"
    TLS = "tls"

    def visit(self, opaque: typing.Callable[[], T_Result], tls: typing.Callable[[], T_Result]) -> T_Result:
        if self is SecretListResponseSecretsItemType.OPAQUE:
            return opaque()
        if self is SecretListResponseSecretsItemType.TLS:
            return tls()
