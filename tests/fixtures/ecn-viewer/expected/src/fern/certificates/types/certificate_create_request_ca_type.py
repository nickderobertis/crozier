

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateCreateRequestCaType(enum.StrEnum):
    """
    Type of CA
    """

    K8S_SECRET = "k8s-secret"
    DIRECT = "direct"
    SELF_SIGNED = "self-signed"

    def visit(
        self,
        k8s_secret: typing.Callable[[], T_Result],
        direct: typing.Callable[[], T_Result],
        self_signed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CertificateCreateRequestCaType.K8S_SECRET:
            return k8s_secret()
        if self is CertificateCreateRequestCaType.DIRECT:
            return direct()
        if self is CertificateCreateRequestCaType.SELF_SIGNED:
            return self_signed()
