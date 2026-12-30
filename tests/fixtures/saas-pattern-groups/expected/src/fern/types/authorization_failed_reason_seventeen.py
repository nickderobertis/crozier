

import typing

from ..core import enum

T_Result = typing.TypeVar("T_Result")


class AuthorizationFailedReasonSeventeen(enum.StrEnum):
    TOO_MANY_REQUESTS = "Too many requests"

    def visit(self, too_many_requests: typing.Callable[[], T_Result]) -> T_Result:
        if self is AuthorizationFailedReasonSeventeen.TOO_MANY_REQUESTS:
            return too_many_requests()
