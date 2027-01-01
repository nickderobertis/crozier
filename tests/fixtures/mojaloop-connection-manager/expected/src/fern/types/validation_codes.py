

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ValidationCodes(enum.StrEnum):
    """
    Identifies the type of validation
    """

    CSR_CERT_SAME_PUBLIC_KEY = "CSR_CERT_SAME_PUBLIC_KEY"
    CSR_CERT_SAME_SUBJECT_INFO = "CSR_CERT_SAME_SUBJECT_INFO"
    CSR_CERT_PUBLIC_PRIVATE_KEY_MATCH = "CSR_CERT_PUBLIC_PRIVATE_KEY_MATCH"
    CERTIFICATE_SIGNED_BY_DFSP_CA = "CERTIFICATE_SIGNED_BY_DFSP_CA"
    CERTIFICATE_VALIDITY = "CERTIFICATE_VALIDITY"
    CERTIFICATE_USAGE_CLIENT = "CERTIFICATE_USAGE_CLIENT"
    CSR_SIGNATURE_VALID = "CSR_SIGNATURE_VALID"
    CSR_PUBLIC_KEY_LENGTH = "CSR_PUBLIC_KEY_LENGTH"
    CSR_SIGNATURE_ALGORITHM = "CSR_SIGNATURE_ALGORITHM"
    CERTIFICATE_USAGE_SERVER = "CERTIFICATE_USAGE_SERVER"
    CERTIFICATE_CHAIN = "CERTIFICATE_CHAIN"
    CA_CERTIFICATE_USAGE = "CA_CERTIFICATE_USAGE"
    CERTIFICATE_VALID_OCSP = "CERTIFICATE_VALID_OCSP"
    CERTIFICATE_VALID_CRL = "CERTIFICATE_VALID_CRL"

    def visit(
        self,
        csr_cert_same_public_key: typing.Callable[[], T_Result],
        csr_cert_same_subject_info: typing.Callable[[], T_Result],
        csr_cert_public_private_key_match: typing.Callable[[], T_Result],
        certificate_signed_by_dfsp_ca: typing.Callable[[], T_Result],
        certificate_validity: typing.Callable[[], T_Result],
        certificate_usage_client: typing.Callable[[], T_Result],
        csr_signature_valid: typing.Callable[[], T_Result],
        csr_public_key_length: typing.Callable[[], T_Result],
        csr_signature_algorithm: typing.Callable[[], T_Result],
        certificate_usage_server: typing.Callable[[], T_Result],
        certificate_chain: typing.Callable[[], T_Result],
        ca_certificate_usage: typing.Callable[[], T_Result],
        certificate_valid_ocsp: typing.Callable[[], T_Result],
        certificate_valid_crl: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ValidationCodes.CSR_CERT_SAME_PUBLIC_KEY:
            return csr_cert_same_public_key()
        if self is ValidationCodes.CSR_CERT_SAME_SUBJECT_INFO:
            return csr_cert_same_subject_info()
        if self is ValidationCodes.CSR_CERT_PUBLIC_PRIVATE_KEY_MATCH:
            return csr_cert_public_private_key_match()
        if self is ValidationCodes.CERTIFICATE_SIGNED_BY_DFSP_CA:
            return certificate_signed_by_dfsp_ca()
        if self is ValidationCodes.CERTIFICATE_VALIDITY:
            return certificate_validity()
        if self is ValidationCodes.CERTIFICATE_USAGE_CLIENT:
            return certificate_usage_client()
        if self is ValidationCodes.CSR_SIGNATURE_VALID:
            return csr_signature_valid()
        if self is ValidationCodes.CSR_PUBLIC_KEY_LENGTH:
            return csr_public_key_length()
        if self is ValidationCodes.CSR_SIGNATURE_ALGORITHM:
            return csr_signature_algorithm()
        if self is ValidationCodes.CERTIFICATE_USAGE_SERVER:
            return certificate_usage_server()
        if self is ValidationCodes.CERTIFICATE_CHAIN:
            return certificate_chain()
        if self is ValidationCodes.CA_CERTIFICATE_USAGE:
            return ca_certificate_usage()
        if self is ValidationCodes.CERTIFICATE_VALID_OCSP:
            return certificate_valid_ocsp()
        if self is ValidationCodes.CERTIFICATE_VALID_CRL:
            return certificate_valid_crl()
