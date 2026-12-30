

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateSigningCa(enum.StrEnum):
    MICROSOFT_CA = "MICROSOFT_CA"
    TAK_SERVER = "TAK_SERVER"

    def visit(self, microsoft_ca: typing.Callable[[], T_Result], tak_server: typing.Callable[[], T_Result]) -> T_Result:
        if self is CertificateSigningCa.MICROSOFT_CA:
            return microsoft_ca()
        if self is CertificateSigningCa.TAK_SERVER:
            return tak_server()
