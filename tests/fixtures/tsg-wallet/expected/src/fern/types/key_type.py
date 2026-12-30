

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class KeyType(enum.StrEnum):
    ED_DSA = "EdDSA"
    ES384 = "ES384"
    X509 = "X509"

    def visit(
        self,
        ed_dsa: typing.Callable[[], T_Result],
        es384: typing.Callable[[], T_Result],
        x509: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is KeyType.ED_DSA:
            return ed_dsa()
        if self is KeyType.ES384:
            return es384()
        if self is KeyType.X509:
            return x509()
