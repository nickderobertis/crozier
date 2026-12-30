

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonThirteen(enum.StrEnum):
    SESSION_HAS_BEEN_REVOKED = "Session has been revoked"

    def visit(self, session_has_been_revoked: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonThirteen.SESSION_HAS_BEEN_REVOKED:
            return session_has_been_revoked()
