

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateRequestFormat(enum.StrEnum):
    PKCS10 = "pkcs10"
    CRMF = "crmf"

    def visit(self, pkcs10: typing.Callable[[], T_Result], crmf: typing.Callable[[], T_Result]) -> T_Result:
        if self is CertificateRequestFormat.PKCS10:
            return pkcs10()
        if self is CertificateRequestFormat.CRMF:
            return crmf()
