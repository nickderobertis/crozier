

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ObjectType(enum.StrEnum):
    X509CERTIFICATE = "x509Certificate"
    SSH_CERTIFICATE = "sshCertificate"
    KEY = "key"
    SECRET = "secret"

    def visit(
        self,
        x509certificate: typing.Callable[[], T_Result],
        ssh_certificate: typing.Callable[[], T_Result],
        key: typing.Callable[[], T_Result],
        secret: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ObjectType.X509CERTIFICATE:
            return x509certificate()
        if self is ObjectType.SSH_CERTIFICATE:
            return ssh_certificate()
        if self is ObjectType.KEY:
            return key()
        if self is ObjectType.SECRET:
            return secret()
