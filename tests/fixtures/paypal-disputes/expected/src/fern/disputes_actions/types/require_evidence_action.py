

import typing

from ...core import enum

T_Result = typing.TypeVar("T_Result")


class RequireEvidenceAction(enum.StrEnum):
    """
    The action. Indicates whether the state change enables the customer or merchant to submit evidence.
    """

    BUYER_EVIDENCE = "BUYER_EVIDENCE"
    SELLER_EVIDENCE = "SELLER_EVIDENCE"

    def visit(
        self, buyer_evidence: typing.Callable[[], T_Result], seller_evidence: typing.Callable[[], T_Result]
    ) -> T_Result:
        if self is RequireEvidenceAction.BUYER_EVIDENCE:
            return buyer_evidence()
        if self is RequireEvidenceAction.SELLER_EVIDENCE:
            return seller_evidence()
