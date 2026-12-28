

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyStoreType(enum.StrEnum):
    JKS = "JKS"
    PKCS12 = "PKCS12"

    def visit(self, jks: typing.Callable[[], T_Result], pkcs12: typing.Callable[[], T_Result]) -> T_Result:
        if self is KeyStoreType.JKS:
            return jks()
        if self is KeyStoreType.PKCS12:
            return pkcs12()
