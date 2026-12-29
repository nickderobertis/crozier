

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonFourteen(enum.StrEnum):
    MAXIMUM_CONCURRENT_SESSIONS_REACHED = "Maximum concurrent sessions reached"

    def visit(self, maximum_concurrent_sessions_reached: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonFourteen.MAXIMUM_CONCURRENT_SESSIONS_REACHED:
            return maximum_concurrent_sessions_reached()
