

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class CbuaeVerifiedClaimVerificationTrustFramework(enum.StrEnum):
    """
    Identifies the trust framework used for customer verification. For UAE the value "FI" is used, to indicate the FI has carried out verification of the customer details based on their processes that adhere to legislation for KYC and AML.
    """

    FI = "FI"

    def visit(self, fi: typing.Callable[[], T_Result]) -> T_Result:
        if self is CbuaeVerifiedClaimVerificationTrustFramework.FI:
            return fi()
