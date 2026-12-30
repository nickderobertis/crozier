

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationAuthenticationFlow(enum.StrEnum):
    MFA = "MFA"
    OTHER = "Other"

    def visit(self, mfa: typing.Callable[[], T_Result], other: typing.Callable[[], T_Result]) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationAuthenticationFlow.MFA:
            return mfa()
        if self is AeDebtorIndicatorsAuthenticationAuthenticationFlow.OTHER:
            return other()
