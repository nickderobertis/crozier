

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateType(enum.StrEnum):
    X509 = "X.509"
    SSH = "SSH"

    def visit(self, x509: typing.Callable[[], T_Result], ssh: typing.Callable[[], T_Result]) -> T_Result:
        if self is CertificateType.X509:
            return x509()
        if self is CertificateType.SSH:
            return ssh()
