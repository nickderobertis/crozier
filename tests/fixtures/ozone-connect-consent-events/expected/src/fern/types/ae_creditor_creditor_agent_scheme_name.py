

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeCreditorCreditorAgentSchemeName(enum.StrEnum):
    """
    The identification scheme for uniquely identifying the Agent.

    * BICFI: The BIC/SWIFT Code
    * Other: Identifier based on non-SWIFT payment system or local market scheme.
    """

    BICFI = "BICFI"
    OTHER = "Other"

    def visit(self, bicfi: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeCreditorCreditorAgentSchemeName.BICFI:
            return bicfi()
        if self is AeCreditorCreditorAgentSchemeName.OTHER:
            return other()
