

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode(enum.StrEnum):
    """
    Current status of the email's certificate chain.
    """

    UNKNOWN = "UNKNOWN"
    CERTIFICATE_VALID = "CERTIFICATE_VALID"
    CERTIFICATE_MISSING = "CERTIFICATE_MISSING"
    CERTIFICATE_EXPIRED = "CERTIFICATE_EXPIRED"
    CERTIFICATE_REVOKED = "CERTIFICATE_REVOKED"

    def visit(
        self,
        unknown: typing.Callable[[], T_Result],
        certificate_valid: typing.Callable[[], T_Result],
        certificate_missing: typing.Callable[[], T_Result],
        certificate_expired: typing.Callable[[], T_Result],
        certificate_revoked: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode.UNKNOWN:
            return unknown()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode.CERTIFICATE_VALID:
            return certificate_valid()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode.CERTIFICATE_MISSING:
            return certificate_missing()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode.CERTIFICATE_EXPIRED:
            return certificate_expired()
        if self is AppsPeopleOzExternalMergedpeopleapiEmailCertificateCertificateStatusStatusCode.CERTIFICATE_REVOKED:
            return certificate_revoked()
