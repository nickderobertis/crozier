

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeVerifiedCopClaimVerificationTrustFramework(enum.StrEnum):
    """
    Identifies the trust framework used for customer verification. Defaults to the KYC/AML applied as the source of truth for account holder details as applied under UAE law for Financial Institutions.
    """

    UAE_FI = "UAE.FI"

    def visit(self, uae_fi: typing.Callable[[], T_Result]) -> T_Result:
        if self is CbuaeVerifiedCopClaimVerificationTrustFramework.UAE_FI:
            return uae_fi()
