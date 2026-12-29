

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AeDebtorIndicatorsAuthenticationChallengeOutcome(enum.StrEnum):
    """
    The result of multi-factor authentication performed by the TPP, with NotPerformed indication the User was not required to authenticate before consenting to the requested payment
    """

    PASS = "Pass"
    FAIL = "Fail"
    NOT_PERFORMED = "NotPerformed"

    def visit(
        self,
        pass_: typing.Callable[[], T_Result],
        fail: typing.Callable[[], T_Result],
        not_performed: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is AeDebtorIndicatorsAuthenticationChallengeOutcome.PASS:
            return pass_()
        if self is AeDebtorIndicatorsAuthenticationChallengeOutcome.FAIL:
            return fail()
        if self is AeDebtorIndicatorsAuthenticationChallengeOutcome.NOT_PERFORMED:
            return not_performed()
