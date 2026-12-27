

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CertificateRevocationReason(enum.StrEnum):
    UNSPECIFIED = "unspecified"
    KEY_COMPROMISE = "keyCompromise"
    C_A_COMPROMISE = "cACompromise"
    AFFILIATION_CHANGED = "affiliationChanged"
    SUPERSEDED = "superseded"
    CESSATION_OF_OPERATION = "cessationOfOperation"
    CERTIFICATE_HOLD = "certificateHold"
    PRIVILEGE_WITHDRAWN = "privilegeWithdrawn"
    A_A_COMPROMISE = "aACompromise"

    def visit(
        self,
        unspecified: typing.Callable[[], T_Result],
        key_compromise: typing.Callable[[], T_Result],
        c_a_compromise: typing.Callable[[], T_Result],
        affiliation_changed: typing.Callable[[], T_Result],
        superseded: typing.Callable[[], T_Result],
        cessation_of_operation: typing.Callable[[], T_Result],
        certificate_hold: typing.Callable[[], T_Result],
        privilege_withdrawn: typing.Callable[[], T_Result],
        a_a_compromise: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is CertificateRevocationReason.UNSPECIFIED:
            return unspecified()
        if self is CertificateRevocationReason.KEY_COMPROMISE:
            return key_compromise()
        if self is CertificateRevocationReason.C_A_COMPROMISE:
            return c_a_compromise()
        if self is CertificateRevocationReason.AFFILIATION_CHANGED:
            return affiliation_changed()
        if self is CertificateRevocationReason.SUPERSEDED:
            return superseded()
        if self is CertificateRevocationReason.CESSATION_OF_OPERATION:
            return cessation_of_operation()
        if self is CertificateRevocationReason.CERTIFICATE_HOLD:
            return certificate_hold()
        if self is CertificateRevocationReason.PRIVILEGE_WITHDRAWN:
            return privilege_withdrawn()
        if self is CertificateRevocationReason.A_A_COMPROMISE:
            return a_a_compromise()
