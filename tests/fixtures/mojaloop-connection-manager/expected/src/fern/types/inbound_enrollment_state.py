

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class InboundEnrollmentState(enum.StrEnum):
    NEW = "NEW"
    CSR_LOADED = "CSR_LOADED"
    CERT_SIGNED = "CERT_SIGNED"
    INVALID = "INVALID"

    def visit(
        self,
        new: typing.Callable[[], T_Result],
        csr_loaded: typing.Callable[[], T_Result],
        cert_signed: typing.Callable[[], T_Result],
        invalid: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is InboundEnrollmentState.NEW:
            return new()
        if self is InboundEnrollmentState.CSR_LOADED:
            return csr_loaded()
        if self is InboundEnrollmentState.CERT_SIGNED:
            return cert_signed()
        if self is InboundEnrollmentState.INVALID:
            return invalid()
