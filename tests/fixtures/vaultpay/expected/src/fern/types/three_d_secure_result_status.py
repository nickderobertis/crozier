

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class ThreeDSecureResultStatus(enum.StrEnum):
    AUTHENTICATED = "authenticated"
    ATTEMPTED = "attempted"
    FAILED = "failed"
    REJECTED = "rejected"
    CHALLENGE_REQUIRED = "challenge_required"

    def visit(
        self,
        authenticated: typing.Callable[[], T_Result],
        attempted: typing.Callable[[], T_Result],
        failed: typing.Callable[[], T_Result],
        rejected: typing.Callable[[], T_Result],
        challenge_required: typing.Callable[[], T_Result],
    ) -> T_Result:
        if self is ThreeDSecureResultStatus.AUTHENTICATED:
            return authenticated()
        if self is ThreeDSecureResultStatus.ATTEMPTED:
            return attempted()
        if self is ThreeDSecureResultStatus.FAILED:
            return failed()
        if self is ThreeDSecureResultStatus.REJECTED:
            return rejected()
        if self is ThreeDSecureResultStatus.CHALLENGE_REQUIRED:
            return challenge_required()
