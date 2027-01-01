

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class Identifier(enum.StrEnum):
    ID_GENERATION = "ID_GENERATION"
    ENDPOINTS = "ENDPOINTS"
    CSR_EXCHANGE = "CSR_EXCHANGE"
    CERTIFICATE_AUTHORITY = "CERTIFICATE_AUTHORITY"
    SERVER_CERTIFICATES_EXCHANGE = "SERVER_CERTIFICATES_EXCHANGE"
    JWS_CERTIFICATES = "JWS_CERTIFICATES"

    def visit(
        self,
        id_generation: typing.Callable[[], T_Result],
        endpoints: typing.Callable[[], T_Result],
        csr_exchange: typing.Callable[[], T_Result],
        certificate_authority: typing.Callable[[], T_Result],
        server_certificates_exchange: typing.Callable[[], T_Result],
        jws_certificates: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is Identifier.ID_GENERATION:
            return id_generation()
        if self is Identifier.ENDPOINTS:
            return endpoints()
        if self is Identifier.CSR_EXCHANGE:
            return csr_exchange()
        if self is Identifier.CERTIFICATE_AUTHORITY:
            return certificate_authority()
        if self is Identifier.SERVER_CERTIFICATES_EXCHANGE:
            return server_certificates_exchange()
        if self is Identifier.JWS_CERTIFICATES:
            return jws_certificates()
